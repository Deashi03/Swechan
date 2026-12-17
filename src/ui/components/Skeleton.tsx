/**
 * 1.16 (etapp 2): what a page shows while its data is read – grey blocks in the shape of the page, instead of
 * the word "Laddar…". Screen readers still hear "Laddar…". The blocks appear after a short delay (CSS), so a
 * page that is ready at once never flashes them.
 */
export function PageSkeleton({ rows = 4 }: { rows?: number }) {
  return (
    <div className="skeleton-page" aria-busy="true">
      <span className="sr-only">Laddar…</span>
      <div className="skeleton skeleton-title" />
      {Array.from({ length: rows }, (_, i) => <div key={i} className="skeleton skeleton-row" />)}
    </div>
  );
}
