import type { Metadata } from 'next'
import { Noto_Sans_JP } from 'next/font/google'
import './globals.css'
import { Providers } from './providers'

const notoSansJP = Noto_Sans_JP({
  subsets: ['latin'],
  variable: '--font-noto-sans-jp',
  display: 'swap',
})

export const metadata: Metadata = {
  title: 'MedPaper - 美容医療論文・文献管理ツール',
  description: '美容医療分野の最新論文を自動収集・AI要約し、エビデンスベースの臨床判断を支援する文献管理プラットフォーム',
  keywords: ['美容医療', '論文', 'AI要約', '文献管理', 'PubMed', '医療'],
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="ja" className={notoSansJP.variable}>
      <body className="min-h-screen bg-gray-50 antialiased">
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  )
}
