import Linkify from "@/components/Linkify";

// Plain text with numbered citations: "[2]" becomes a small link to source 2.
export default function Cited({ text }: { text: string }) {
  const parts = text.split(/(\[\d+\])/g);
  return (
    <>
      {parts.map((p, i) => {
        const m = p.match(/^\[(\d+)\]$/);
        return m ? <a key={i} href={`#src-${m[1]}`} className="cite" aria-label={`Source ${m[1]}`}>[{m[1]}]</a> : <Linkify key={i} text={p} />;
      })}
    </>
  );
}
