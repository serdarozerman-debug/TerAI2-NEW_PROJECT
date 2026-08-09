import Link from 'next/link'

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      {/* Navigation */}
      <nav className="flex justify-between items-center p-6 container-main">
        <div className="text-2xl font-bold text-primary">🧠 TerAI2</div>
        <div className="space-x-4">
          <Link href="/auth/login" className="text-gray-700 hover:text-primary transition">
            Giriş Yap
          </Link>
          <Link href="/auth/register" className="btn-primary">
            Kayıt Ol
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container-main py-20 text-center">
        <h1 className="text-5xl font-bold text-gray-900 dark:text-white mb-6">
          🧠 TerAI2: AI Psikolog Simulatörü
        </h1>
        <p className="text-xl text-gray-700 dark:text-gray-300 mb-4 max-w-2xl mx-auto">
          Psikoloji öğrencileri için, danışan rolünde bir yapay zekâ psikologla Türkçe konuşarak, 
          her terapist hamlesinin hangi mikro-beceriye ve hangi ekol tekniğine karşılık geldiğini 
          canlı olarak gördükleri klinik beceri gözlem ve pratik platformu.
        </p>
        <p className="text-lg text-gray-600 dark:text-gray-400 mb-8">
          Gözlemsel öğrenme + Videomodel + Deliberate Practice
        </p>

        {/* CTA Buttons */}
        <div className="flex gap-4 justify-center mb-12">
          <Link href="/auth/register" className="px-8 py-3 bg-primary text-white rounded-lg hover:bg-blue-700 transition text-lg font-medium">
            Ücretsiz Başla
          </Link>
          <button className="px-8 py-3 border-2 border-primary text-primary rounded-lg hover:bg-primary hover:text-white transition text-lg font-medium">
            Daha Fazla Bilgi
          </button>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-16">
          <div className="card">
            <div className="text-4xl mb-4">📚</div>
            <h3 className="text-xl font-bold mb-2 text-gray-900 dark:text-white">5 Ekol</h3>
            <p className="text-gray-600 dark:text-gray-400">
              BDT, Psikodinamik, Hümanistik, Sistemik, EMDR
            </p>
          </div>

          <div className="card">
            <div className="text-4xl mb-4">🎯</div>
            <h3 className="text-xl font-bold mb-2 text-gray-900 dark:text-white">Canlı Etiketleme</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Mikro-beceri ve teknik tanımlamaları gerçek zamanda görmek
            </p>
          </div>

          <div className="card">
            <div className="text-4xl mb-4">📊</div>
            <h3 className="text-xl font-bold mb-2 text-gray-900 dark:text-white">Detaylı Analiz</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Konuşma dinamikleri, etiket kapsamı ve ilerleme grafiği
            </p>
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mt-16">
          <div className="text-center">
            <div className="text-4xl font-bold text-primary mb-2">6</div>
            <p className="text-gray-600 dark:text-gray-400">Tamamlanan Faz</p>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-success mb-2">10</div>
            <p className="text-gray-600 dark:text-gray-400">Proje Belgesi</p>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-warning mb-2">4</div>
            <p className="text-gray-600 dark:text-gray-400">Paket</p>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-danger mb-2">✅</div>
            <p className="text-gray-600 dark:text-gray-400">Hazır</p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-gray-200 dark:border-gray-700 mt-20 py-8">
        <div className="container-main text-center text-gray-600 dark:text-gray-400">
          <p>© 2026 TerAI2 - AI Psychology Simulator for Turkish Psychology Students</p>
          <p className="mt-2">
            <Link href="/privacy" className="hover:text-primary transition">Gizlilik</Link>
            {' '} | {' '}
            <Link href="/terms" className="hover:text-primary transition">Koşullar</Link>
          </p>
        </div>
      </footer>
    </main>
  )
}
