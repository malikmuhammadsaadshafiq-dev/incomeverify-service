'use client';

import { Provider as JotaiProvider } from 'jotai';
import { Suspense } from 'react';

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <JotaiProvider>
      <Suspense>
        {children}
      </Suspense>
    </JotaiProvider>
  );
}