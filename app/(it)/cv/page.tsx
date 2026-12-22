import type { Metadata } from 'next';
import { SITE_NAME } from '@/lib/site';

// Pagina non linkata: non compare in menu, footer o sitemap.
// Non indicizzata dai motori di ricerca, ma raggiungibile con l'URL diretto.
export const metadata: Metadata = {
  title: 'Curriculum vitae | Christian Zanchetta',
  robots: { index: false, follow: false },
  openGraph: {
    title: 'Curriculum vitae | Christian Zanchetta',
    type: 'website',
    siteName: SITE_NAME
  }
};

export default function CvPage() {
  return (
    <div className="container mx-auto px-4">
      <div className="mx-auto max-w-2xl pt-10 pb-20">
        <h1 className="text-3xl font-bold leading-tight text-fis-logo md:text-4xl">
          Curriculum vitae
        </h1>
        <p className="mt-6 text-lg leading-relaxed text-gray-700">
          Christian Zanchetta, Frontend Lead (React / Next.js) e Full-stack
          (JS / headless).
        </p>
        <a
          href="/downloads/Christian-Zanchetta-CV.pdf"
          download="Christian-Zanchetta-CV.pdf"
          className="mt-8 inline-flex items-center rounded-lg bg-fis-logo px-6 py-3 font-semibold text-white shadow-sm transition hover:opacity-90"
        >
          Scarica il CV in PDF
        </a>
      </div>
    </div>
  );
}
