import httpx
from typing import List, Dict, Optional
from datetime import datetime
import time
from Bio import Entrez
from app.core.config import settings


class PubMedService:
    """PubMed API連携サービス"""

    def __init__(self):
        # Entrezの設定
        Entrez.email = settings.PUBMED_EMAIL
        if settings.PUBMED_API_KEY:
            Entrez.api_key = settings.PUBMED_API_KEY
        self.delay = settings.PUBMED_FETCH_DELAY

    async def search_papers(
        self,
        query: str,
        max_results: int = 100,
        sort: str = "pub_date",
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
    ) -> List[str]:
        """
        PubMedで論文を検索し、PubMed IDのリストを返す

        Args:
            query: 検索クエリ
            max_results: 最大取得件数
            sort: ソート方法 (pub_date, relevance)
            date_from: 開始日 (YYYY/MM/DD)
            date_to: 終了日 (YYYY/MM/DD)

        Returns:
            PubMed IDのリスト
        """
        # 検索クエリの構築
        search_query = query
        if date_from or date_to:
            date_range = ""
            if date_from:
                date_range += date_from
            date_range += ":"
            if date_to:
                date_range += date_to
            search_query += f" AND ({date_range}[pdat])"

        # 検索実行
        handle = Entrez.esearch(
            db="pubmed",
            term=search_query,
            retmax=max_results,
            sort=sort,
        )
        record = Entrez.read(handle)
        handle.close()

        # PubMed IDのリストを取得
        id_list = record.get("IdList", [])
        return id_list

    async def fetch_paper_details(self, pubmed_ids: List[str]) -> List[Dict]:
        """
        PubMed IDから論文の詳細情報を取得

        Args:
            pubmed_ids: PubMed IDのリスト

        Returns:
            論文詳細情報のリスト
        """
        if not pubmed_ids:
            return []

        # バッチサイズで分割（一度に取得できる上限）
        batch_size = 100
        all_papers = []

        for i in range(0, len(pubmed_ids), batch_size):
            batch_ids = pubmed_ids[i:i + batch_size]

            # 詳細情報取得
            handle = Entrez.efetch(
                db="pubmed",
                id=",".join(batch_ids),
                rettype="medline",
                retmode="xml",
            )
            records = Entrez.read(handle)
            handle.close()

            # パース
            for article in records.get("PubmedArticle", []):
                paper = self._parse_pubmed_article(article)
                if paper:
                    all_papers.append(paper)

            # レート制限を守る
            if i + batch_size < len(pubmed_ids):
                time.sleep(self.delay)

        return all_papers

    def _parse_pubmed_article(self, article: Dict) -> Optional[Dict]:
        """PubMed記事をパースして論文情報を抽出"""
        try:
            medline = article.get("MedlineCitation", {})
            pubmed_data = article.get("PubmedData", {})
            article_data = medline.get("Article", {})

            # PubMed ID
            pubmed_id = str(medline.get("PMID", ""))

            # タイトル
            title = article_data.get("ArticleTitle", "")

            # 著者
            authors_list = article_data.get("AuthorList", [])
            authors = ", ".join([
                f"{author.get('LastName', '')} {author.get('ForeName', '')}".strip()
                for author in authors_list
                if author.get("LastName")
            ])

            # ジャーナル
            journal = article_data.get("Journal", {}).get("Title", "")

            # 出版日
            pub_date = article_data.get("Journal", {}).get("JournalIssue", {}).get("PubDate", {})
            year = pub_date.get("Year", "")
            month = pub_date.get("Month", "01")
            day = pub_date.get("Day", "01")

            # 月を数値に変換
            month_map = {
                "Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04",
                "May": "05", "Jun": "06", "Jul": "07", "Aug": "08",
                "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"
            }
            if month in month_map:
                month = month_map[month]

            publication_date = None
            if year:
                try:
                    publication_date = f"{year}-{month.zfill(2)}-{day.zfill(2)}"
                except:
                    publication_date = f"{year}-01-01"

            # アブストラクト
            abstract_texts = article_data.get("Abstract", {}).get("AbstractText", [])
            if isinstance(abstract_texts, list):
                abstract = " ".join([str(text) for text in abstract_texts])
            else:
                abstract = str(abstract_texts) if abstract_texts else ""

            # キーワード
            keywords = []
            keyword_list = medline.get("KeywordList", [])
            if keyword_list:
                keywords = [str(kw) for kw in keyword_list[0]]

            # DOI
            doi = None
            article_id_list = pubmed_data.get("ArticleIdList", [])
            for article_id in article_id_list:
                if article_id.attributes.get("IdType") == "doi":
                    doi = str(article_id)
                    break

            # URL
            url = f"https://pubmed.ncbi.nlm.nih.gov/{pubmed_id}/"

            return {
                "pubmed_id": pubmed_id,
                "doi": doi,
                "title_en": title,
                "authors": authors,
                "journal": journal,
                "publication_date": publication_date,
                "abstract_en": abstract,
                "keywords": keywords,
                "url": url,
            }

        except Exception as e:
            print(f"Error parsing article: {e}")
            return None

    async def search_by_category(
        self,
        category: str,
        max_results: int = 50,
        days_back: int = 30,
    ) -> List[Dict]:
        """
        カテゴリ別に論文を検索

        Args:
            category: カテゴリ (eyelid, nose, facial, etc.)
            max_results: 最大取得件数
            days_back: 何日前まで遡るか

        Returns:
            論文リスト
        """
        # カテゴリ別の検索キーワード
        category_keywords = {
            "eyelid": "blepharoplasty OR double eyelid OR ptosis surgery OR epicanthoplasty",
            "nose": "rhinoplasty OR nose augmentation OR alar reduction OR tip plasty",
            "facial": "facial contouring OR jaw reduction OR zygoma reduction OR genioplasty",
            "injection": "dermal filler OR hyaluronic acid OR botulinum toxin OR fat grafting",
            "skin": "laser therapy OR chemical peeling OR microneedling OR skin rejuvenation",
            "liposuction": "liposuction OR body contouring OR fat removal",
            "breast": "breast augmentation OR mammoplasty OR breast implant",
        }

        query = category_keywords.get(category, "")
        if not query:
            return []

        # 日付範囲を計算
        from datetime import datetime, timedelta
        date_to = datetime.now()
        date_from = date_to - timedelta(days=days_back)

        date_from_str = date_from.strftime("%Y/%m/%d")
        date_to_str = date_to.strftime("%Y/%m/%d")

        # 検索実行
        pubmed_ids = await self.search_papers(
            query=query,
            max_results=max_results,
            date_from=date_from_str,
            date_to=date_to_str,
        )

        # 詳細取得
        papers = await self.fetch_paper_details(pubmed_ids)

        # カテゴリを追加
        for paper in papers:
            paper["category"] = category

        return papers
