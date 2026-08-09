import type { Metadata } from 'next'
import { Providers } from './providers'
import './globals.css'

export const metadata: Metadata = {
  title: 'TerAI2 - AI Psychology Simulator',
  description: 'Clinical skills observation platform for psychology students',
  keywords: ['psychology', 'education', 'AI', 'therapy', 'simulation'],
  authors: [{ name: 'TerAI2 Team' }],
  openGraph: {
    title: 'TerAI2',
    description: 'AI-powered clinical skills observation platform',
    type: 'website',
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="tr">
      <head>
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="theme-color" content="#2563EB" />
      </head>
      <body className="bg-gray-50 dark:bg-gray-900">
        <Providers>
          <div className="min-h-screen">
            {children}
          </div>
        </Providers>
      </body>
    </html>
  )
}
