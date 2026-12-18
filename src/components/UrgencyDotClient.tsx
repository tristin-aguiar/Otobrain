export function UrgencyDotClient({ urgency }: { urgency?: string | null }) {
  if (!urgency) return null;
  return <span className={"dot dot-" + urgency.toLowerCase()} title={urgency} aria-label={urgency} role="img" />;
}
