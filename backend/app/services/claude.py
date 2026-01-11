from anthropic import Anthropic
from typing import Optional
from app.core.config import settings


class ClaudeService:
    """Claude API要約・翻訳サービス"""

    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        self.model = settings.CLAUDE_MODEL
        self.temperature = settings.SUMMARY_TEMPERATURE

    async def summarize_paper(
        self,
        title: str,
        abstract: str,
        max_length: int = 300,
    ) -> str:
        """
        論文を日本語で要約

        Args:
            title: 論文タイトル（英語）
            abstract: アブストラクト（英語）
            max_length: 要約の最大文字数

        Returns:
            日本語要約
        """
        prompt = f"""以下の美容医療論文のアブストラクトを、日本の美容外科医向けに要約してください。

【要約形式】
• 目的: この研究の目的
• 方法: 対象患者数、施術方法、評価方法
• 結果: 主要な結果（数値を含む）
• 結論: 臨床的意義

【タイトル】
{title}

【アブストラクト】
{abstract}

【注意事項】
- 専門用語は日本の美容外科医が理解できるレベルで記載
- 統計的有意性がある場合は p値を記載
- 合併症・副作用があれば必ず言及
- {max_length}文字以内で簡潔にまとめる
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            temperature=self.temperature,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        summary = response.content[0].text.strip()
        return summary

    async def translate_to_japanese(
        self,
        text: str,
        context: str = "medical",
    ) -> str:
        """
        英語テキストを日本語に翻訳

        Args:
            text: 英語テキスト
            context: コンテキスト (medical, title, abstract)

        Returns:
            日本語翻訳
        """
        if context == "title":
            prompt = f"""以下の医学論文タイトルを日本語に翻訳してください。
専門用語は日本医学会の標準訳語を使用し、読みやすく自然な日本語にしてください。

【タイトル】
{text}

【翻訳】
"""
        elif context == "abstract":
            prompt = f"""以下の医学論文アブストラクトを日本語に翻訳してください。
専門用語は日本医学会の標準訳語を使用し、医師が読みやすい正確な翻訳にしてください。

【アブストラクト】
{text}

【翻訳】
"""
        else:
            prompt = f"""以下の医療関連テキストを日本語に翻訳してください。

【テキスト】
{text}

【翻訳】
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            temperature=0.3,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        translation = response.content[0].text.strip()
        return translation

    async def categorize_paper(
        self,
        title: str,
        abstract: str,
        keywords: list[str],
    ) -> str:
        """
        論文を自動カテゴリ分類

        Args:
            title: タイトル
            abstract: アブストラクト
            keywords: キーワード

        Returns:
            カテゴリ (eyelid, nose, facial, injection, skin, liposuction, breast, other)
        """
        keywords_str = ", ".join(keywords) if keywords else "なし"

        prompt = f"""以下の美容医療論文を、適切なカテゴリに分類してください。

【カテゴリ選択肢】
- eyelid: 二重まぶた、眼瞼形成
- nose: 鼻形成
- facial: 輪郭形成
- injection: 注入治療（フィラー、ボトックス）
- skin: 皮膚治療（レーザー、ピーリング）
- liposuction: 脂肪吸引
- breast: 豊胸
- other: その他

【論文情報】
タイトル: {title}
キーワード: {keywords_str}
アブストラクト: {abstract[:300]}...

【指示】
上記の論文が最も当てはまるカテゴリを1つだけ選び、カテゴリ名のみを回答してください。
回答例: eyelid
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=50,
            temperature=0.1,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        category = response.content[0].text.strip().lower()

        # バリデーション
        valid_categories = ["eyelid", "nose", "facial", "injection", "skin", "liposuction", "breast", "other"]
        if category not in valid_categories:
            category = "other"

        return category
