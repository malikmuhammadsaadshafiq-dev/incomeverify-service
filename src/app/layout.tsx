import type { Metadata } from 'next';
import { GeistSans } from 'geist/font/sans';
import { GeistMono } from 'geist/font/mono';
import { Providers } from './providers';
import './globals.css';

export const metadata: Metadata = {
  title: 'InVerify - Income Verification for Self-Employed',
  description: 'Professional income verification service for freelancers, contractors, and self-employed business owners. Connect your accounts, generate reports, and verify your income with confidence.',
  keywords: 'income verification, self-employed, freelancers, contractors, financial reports, stripe, paypal',
  authors: [{ name: 'InVerify' }],
  openGraph: {
    title: 'InVerify - Income Verification for Self-Employed',
    description: 'Professional income verification service for freelancers and contractors',
    url: 'https://inverify.fyi',
    siteName: 'InVerify',
    images: [
      {
        url: '/og-image.png',
        width: 1200,
        height: 630,
        alt: 'InVerify Income Verification',
      },
    ],
    locale: 'en_US',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'InVerify - Income Verification',
    description: 'Professional income verification for self-employed professionals',
    images: ['/twitter-image.png'],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
    },
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning className={`${GeistSans.variable} ${GeistMono.variable}`}>
      <body className={`${GeistSans.className} antialiased`}>
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  );
}