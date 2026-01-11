import { Search, BookOpen, Sparkles, TrendingUp } from 'lucide-react'
import Link from 'next/link'

export default function HomePage() {
  return (
    <div className="min-h-screen">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <BookOpen className="h-8 w-8 text-primary-600" />
              <h1 className="text-2xl font-bold text-gray-900">MedPaper</h1>
            </div>
            <nav className="flex items-center space-x-6">
              <Link href="/papers" className="text-gray-600 hover:text-gray-900">
                論文検索
              </Link>
              <Link href="/categories" className="text-gray-600 hover:text-gray-900">
                施術別
              </Link>
              <Link href="/library" className="text-gray-600 hover:text-gray-900">
                マイライブラリ
              </Link>
              <Link href="/login" className="btn-secondary">
                ログイン
              </Link>
              <Link href="/signup" className="btn-primary">
                無料で始める
              </Link>
            </nav>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="bg-gradient-to-b from-primary-50 to-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h1 className="text-5xl font-bold text-gray-900 mb-6">
              美容医療の臨床判断を、<br />
              <span className="text-primary-600">最新エビデンス</span>で支える
            </h1>
            <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
              PubMedから自動収集した論文をAIが要約。日本語で読める、美容医療に特化した文献管理ツール。
            </p>
            <div className="flex items-center justify-center space-x-4">
              <Link href="/signup" className="btn-primary text-lg px-8 py-3">
                今すぐ始める
              </Link>
              <Link href="/demo" className="btn-secondary text-lg px-8 py-3">
                デモを見る
              </Link>
            </div>
          </div>

          {/* Search Bar */}
          <div className="mt-12 max-w-3xl mx-auto">
            <div className="relative">
              <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
              <input
                type="text"
                placeholder="論文を検索... (例: 二重まぶた 合併症)"
                className="w-full pl-12 pr-4 py-4 text-lg border-2 border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-center mb-12">主な機能</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="card text-center">
              <div className="inline-flex items-center justify-center w-16 h-16 bg-primary-100 rounded-full mb-4">
                <Search className="h-8 w-8 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold mb-3">論文自動収集</h3>
              <p className="text-gray-600">
                PubMed APIから美容医療関連の最新論文を毎日自動収集。手動検索の手間を削減。
              </p>
            </div>

            <div className="card text-center">
              <div className="inline-flex items-center justify-center w-16 h-16 bg-primary-100 rounded-full mb-4">
                <Sparkles className="h-8 w-8 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold mb-3">AI要約・翻訳</h3>
              <p className="text-gray-600">
                Claude APIが英語論文を日本語で要約。目的・方法・結果・結論を200-300文字で把握。
              </p>
            </div>

            <div className="card text-center">
              <div className="inline-flex items-center justify-center w-16 h-16 bg-primary-100 rounded-full mb-4">
                <TrendingUp className="h-8 w-8 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold mb-3">施術別エビデンス</h3>
              <p className="text-gray-600">
                二重・鼻・輪郭など施術別に整理。合併症データや推奨論文もキュレーション。
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Latest Papers Preview */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between mb-8">
            <h2 className="text-3xl font-bold">最新論文</h2>
            <Link href="/papers" className="text-primary-600 hover:text-primary-700 font-medium">
              すべて見る →
            </Link>
          </div>
          <div className="grid gap-6">
            {/* Placeholder for paper cards */}
            <div className="card">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <span className="inline-block px-3 py-1 bg-primary-100 text-primary-700 text-sm font-medium rounded-full mb-2">
                    二重まぶた
                  </span>
                  <h3 className="text-xl font-semibold mb-2">
                    論文データを読み込み中...
                  </h3>
                  <p className="text-gray-600 mb-4">
                    バックエンドAPI接続後に論文が表示されます
                  </p>
                  <div className="flex items-center text-sm text-gray-500 space-x-4">
                    <span>2025年12月</span>
                    <span>•</span>
                    <span>Plastic and Reconstructive Surgery</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <BookOpen className="h-6 w-6" />
                <span className="text-lg font-bold">MedPaper</span>
              </div>
              <p className="text-gray-400 text-sm">
                美容医療の知をつなぐ文献管理プラットフォーム
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">プロダクト</h4>
              <ul className="space-y-2 text-sm text-gray-400">
                <li><Link href="/features">機能</Link></li>
                <li><Link href="/pricing">料金</Link></li>
                <li><Link href="/demo">デモ</Link></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">サポート</h4>
              <ul className="space-y-2 text-sm text-gray-400">
                <li><Link href="/docs">ドキュメント</Link></li>
                <li><Link href="/faq">FAQ</Link></li>
                <li><Link href="/contact">お問い合わせ</Link></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">会社</h4>
              <ul className="space-y-2 text-sm text-gray-400">
                <li><Link href="/about">私たちについて</Link></li>
                <li><Link href="/privacy">プライバシーポリシー</Link></li>
                <li><Link href="/terms">利用規約</Link></li>
              </ul>
            </div>
          </div>
          <div className="mt-8 pt-8 border-t border-gray-800 text-center text-sm text-gray-400">
            <p>© 2026 MedPaper. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
