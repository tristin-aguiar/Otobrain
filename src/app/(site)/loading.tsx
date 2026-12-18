// Shown while a page loads: grey placeholder rows instead of a blank screen.
export default function Loading() {
  return (
    <div className="home" aria-busy="true" aria-label="Loading">
      <div className="skeleton" style={{ height: 34, width: "45%" }} />
      <div className="skeleton" style={{ height: 44 }} />
      {[0, 1, 2, 3, 4].map((i) => <div key={i} className="skeleton" style={{ height: 52 }} />)}
    </div>
  );
}
