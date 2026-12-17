import Link from "next/link";
import { getSessionProfile } from "@/lib/supabase/server";
import { ITEM_META, ITEM_TYPES, RESOURCE_KINDS, refKey, resolveItems, type ItemRef, type ItemType } from "@/lib/resources";
import { addChapterResource, addRelated, addResource, attachResource, detachResource, removeRelated } from "@/lib/resource-actions";

type Resource = {
  id: number;
  kind: string;
  title: string;
  url: string | null;
  source: string | null;
  description: string | null;
  chapter_id: number | null;
  chapters?: { id: number; number: number; title: string; textbook_id: number; textbooks?: { short_name: string; edition: string | null } | null } | null;
};

// How many resources and related items an entry has, for the tab label.
export async function resourceCount(itemType: ItemType, itemId: number) {
  const { supabase } = await getSessionProfile();
  const [{ count: r }, { count: l }] = await Promise.all([
    supabase.from("resource_links").select("resource_id", { count: "exact", head: true }).eq("item_type", itemType).eq("item_id", itemId),
    supabase
      .from("library_links")
      .select("id", { count: "exact", head: true })
      .or(`and(from_type.eq.${itemType},from_id.eq.${itemId}),and(to_type.eq.${itemType},to_id.eq.${itemId})`),
  ]);
  return (r || 0) + (l || 0);
}

const ExternalIcon = () => (
  <svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" style={{ flex: "none" }}>
    <path d="M7 1.5h3.5V5M10.5 1.5 5.5 6.5M9 7.5v2.5a.5.5 0 0 1-.5.5h-6.5a.5.5 0 0 1-.5-.5V3.5a.5.5 0 0 1 .5-.5H4.5" fill="none" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

// The Resources tab on a library item: textbook chapters, podcasts, lectures
// and other links, plus related Otobrain pages. Everything links both ways.
export default async function ResourcesPanel({ itemType, itemId, path }: { itemType: ItemType; itemId: number; path: string }) {
  const { supabase, isAdmin } = await getSessionProfile();

  const [{ data: linkRows }, { data: relRows }] = await Promise.all([
    supabase
      .from("resource_links")
      .select("resource_id, resources(*, chapters(id, number, title, textbook_id, textbooks(short_name, edition)))")
      .eq("item_type", itemType)
      .eq("item_id", itemId)
      .order("created_at"),
    supabase
      .from("library_links")
      .select("*")
      .or(`and(from_type.eq.${itemType},from_id.eq.${itemId}),and(to_type.eq.${itemType},to_id.eq.${itemId})`),
  ]);
  const resources: Resource[] = (linkRows || []).map((r: any) => r.resources).filter(Boolean);
  const ids = resources.map((r) => r.id);

  // Other pages that use the same resources ("Also on").
  const { data: elsewhere } = ids.length
    ? await supabase.from("resource_links").select("resource_id, item_type, item_id").in("resource_id", ids)
    : { data: [] as any[] };
  const others = (elsewhere || []).filter((l: any) => !(l.item_type === itemType && l.item_id === itemId));

  // Related library items, whichever side of the link this item is on.
  const related = (relRows || [])
    .map((l: any) => (l.from_type === itemType && l.from_id === itemId ? { linkId: l.id, type: l.to_type, id: l.to_id } : { linkId: l.id, type: l.from_type, id: l.from_id }))
    .filter((r: any) => ITEM_TYPES.includes(r.type));

  const names = await resolveItems(supabase, [...others.map((o: any) => ({ type: o.item_type, id: o.item_id })), ...related] as ItemRef[]);
  const relatedShown = related.map((r: any) => ({ ...r, item: names.get(refKey(r)) })).filter((r: any) => r.item);

  const groups = RESOURCE_KINDS.map((k) => ({ ...k, items: resources.filter((r) => r.kind === k.key) })).filter((g) => g.items.length);

  return (
    <div className="stack" style={{ gap: 16 }}>
      {resources.length === 0 && relatedShown.length === 0 && (
        <div className="empty">No resources yet.{isAdmin ? " Add a textbook chapter, podcast, lecture or slide deck below." : ""}</div>
      )}

      {groups.map((g) => (
        <section key={g.key} className="card" aria-labelledby={`res-${g.key}`}>
          <div className="between" style={{ alignItems: "center" }}>
            <h2 id={`res-${g.key}`}>{g.plural}</h2>
            <span className="small muted">{g.items.length}</span>
          </div>
          <ul style={{ listStyle: "none", padding: 0, gap: 0 }}>
            {g.items.map((r, i) => {
              const ch = r.chapters;
              const also = others.filter((o: any) => o.resource_id === r.id).map((o: any) => names.get(`${o.item_type}:${o.item_id}`)).filter(Boolean);
              return (
                <li key={r.id} className="res-item" style={i ? { borderTop: "1px solid var(--line)" } : undefined}>
                  <div className="stack" style={{ gap: 4, minWidth: 0, flex: 1 }}>
                    {ch ? (
                      <>
                        <span className="small muted">{ch.textbooks?.short_name}{ch.textbooks?.edition ? `, ${ch.textbooks.edition} ed.` : ""} · Chapter {ch.number}</span>
                        <Link className="res-title" href={`/curriculum?book=${ch.textbook_id}&ch=${ch.id}#chapter`}>{ch.title}</Link>
                      </>
                    ) : (
                      <>
                        {r.source && <span className="small muted">{r.source}</span>}
                        {r.url ? (
                          <a className="res-title" href={r.url} target="_blank" rel="noreferrer">{r.title} <ExternalIcon /></a>
                        ) : (
                          <span className="res-title" style={{ color: "var(--ink)" }}>{r.title}</span>
                        )}
                      </>
                    )}
                    {r.description && <span style={{ fontSize: 14, color: "var(--muted2)", lineHeight: 1.45 }}>{r.description}</span>}
                    {also.length > 0 && (
                      <div className="row" style={{ gap: 6, marginTop: 2 }}>
                        <span className="small muted">Also on</span>
                        {also.map((a: any) => (
                          <Link key={refKey(a)} className="pill" href={`${a.href}?tab=resources`}>{a.label}: {a.title}</Link>
                        ))}
                      </div>
                    )}
                  </div>
                  <div className="row" style={{ gap: 6, flex: "none" }}>
                    {ch && <span className="small muted">In curriculum</span>}
                    {isAdmin && (
                      <form action={detachResource.bind(null, r.id, itemType, itemId, path)}>
                        <button className="btn btn-sm" type="submit" aria-label={`Remove ${ch ? ch.title : r.title} from this page`}>Remove</button>
                      </form>
                    )}
                  </div>
                </li>
              );
            })}
          </ul>
        </section>
      ))}

      {relatedShown.length > 0 && (
        <section className="card" aria-labelledby="res-related">
          <h2 id="res-related">Related in Otobrain</h2>
          <div className="row" style={{ gap: 8 }}>
            {relatedShown.map((r: any) => (
              <span key={r.linkId} className="row" style={{ gap: 2 }}>
                <Link className="pill" href={r.item.href}>
                  <span className="muted" style={{ marginRight: 6 }}>{r.item.label}</span>{r.item.title}
                </Link>
                {isAdmin && (
                  <form action={removeRelated.bind(null, r.linkId, path)}>
                    <button className="btn btn-sm" type="submit" style={{ minHeight: 30, padding: "0 8px", border: 0, background: "transparent", color: "var(--muted)" }} aria-label={`Unlink ${r.item.title}`}>✕</button>
                  </form>
                )}
              </span>
            ))}
          </div>
        </section>
      )}

      {isAdmin && <AdminForms itemType={itemType} itemId={itemId} path={path} linkedIds={ids} relatedKeys={related.map((r: any) => refKey(r))} />}
    </div>
  );
}

async function AdminForms({ itemType, itemId, path, linkedIds, relatedKeys }: { itemType: ItemType; itemId: number; path: string; linkedIds: number[]; relatedKeys: string[] }) {
  const { supabase } = await getSessionProfile();
  const [{ data: books }, { data: chapters }, { data: library }, entries] = await Promise.all([
    supabase.from("textbooks").select("id, short_name").order("sort"),
    supabase.from("chapters").select("textbook_id, number, title").order("textbook_id").order("number"),
    supabase.from("resources").select("id, kind, title, source, chapters(number, textbooks(short_name))").order("title"),
    Promise.all(
      ITEM_TYPES.map(async (t) => {
        const m = ITEM_META[t];
        const { data } = await supabase.from(m.table).select(`id, ${m.titleField}`).order(m.titleField);
        return { type: t, label: m.label, rows: (data || []).map((r: any) => ({ id: r.id, title: r[m.titleField] })) };
      })
    ),
  ]);
  const bookName = new Map((books || []).map((b: any) => [b.id, b.short_name]));
  const attachable = (library || []).filter((r: any) => !linkedIds.includes(r.id));
  const kinds = RESOURCE_KINDS.filter((k) => k.key !== "textbook");

  return (
    <section className="card" style={{ gap: 14, borderStyle: "dashed" }} aria-labelledby="res-admin">
      <h2 id="res-admin">Add to this page <span className="small muted" style={{ fontWeight: 500 }}>· admin</span></h2>

      <details open={linkedIds.length === 0}>
        <summary className="res-summary">Textbook chapter</summary>
        <form action={addChapterResource.bind(null, itemType, itemId, path)} className="stack" style={{ gap: 10, marginTop: 10 }}>
          <label className="field">
            Chapter
            <input name="chapter" list="chapter-options" required placeholder="Type a book or chapter title, e.g. Cummings vestibular" autoComplete="off" />
            <datalist id="chapter-options">
              {(chapters || []).map((c: any) => (
                <option key={`${c.textbook_id}-${c.number}`} value={`${bookName.get(c.textbook_id)} ch. ${c.number} — ${c.title}`} />
              ))}
            </datalist>
            <span className="hint">Pick from the list. The chapter links to its place in the curriculum.</span>
          </label>
          <label className="field">
            Why read it (optional)
            <input name="description" placeholder="e.g. Best overview of workup and staging" />
          </label>
          <div><button className="btn btn-sm btn-primary" type="submit">Add chapter</button></div>
        </form>
      </details>

      <details>
        <summary className="res-summary">Podcast, didactic, lecture, slides, article or video</summary>
        <form action={addResource.bind(null, itemType, itemId, path)} className="stack" style={{ gap: 10, marginTop: 10 }}>
          <div className="grid-auto" style={{ gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: 10 }}>
            <label className="field">
              Type
              <select name="kind" defaultValue="podcast">
                {kinds.map((k) => <option key={k.key} value={k.key}>{k.label}</option>)}
                <option value="textbook">Textbook (not in the curriculum)</option>
              </select>
            </label>
            <label className="field">
              Source or presenter
              <input name="source" placeholder="e.g. ENT in a Nutshell, Dr. Friedland, PGY-3 Grand Rounds" />
            </label>
          </div>
          <label className="field">
            Title *
            <input name="title" required placeholder="e.g. Vestibular schwannoma: watch, wait or treat?" />
          </label>
          <label className="field">
            Link
            <input name="url" type="url" inputMode="url" placeholder="https://…  (Google Drive or OneDrive links work for slide decks)" />
          </label>
          <label className="field">
            Why it&apos;s useful (optional)
            <input name="description" placeholder="e.g. 20-minute episode, good for the drive in" />
          </label>
          <div><button className="btn btn-sm btn-primary" type="submit">Add resource</button></div>
        </form>
      </details>

      {attachable.length > 0 && (
        <details>
          <summary className="res-summary">A resource already used on another page</summary>
          <form action={attachResource.bind(null, itemType, itemId, path)} className="row" style={{ gap: 10, marginTop: 10, alignItems: "flex-end" }}>
            <label className="field" style={{ flex: "1 1 300px" }}>
              Resource
              <select name="resource_id" required defaultValue="">
                <option value="" disabled>Choose…</option>
                {RESOURCE_KINDS.map((k) => {
                  const rs = attachable.filter((r: any) => r.kind === k.key);
                  if (!rs.length) return null;
                  return (
                    <optgroup key={k.key} label={k.plural}>
                      {rs.map((r: any) => (
                        <option key={r.id} value={r.id}>
                          {r.chapters ? `${r.chapters.textbooks?.short_name} ch. ${r.chapters.number} — ${r.title}` : r.source ? `${r.title} (${r.source})` : r.title}
                        </option>
                      ))}
                    </optgroup>
                  );
                })}
              </select>
            </label>
            <button className="btn btn-sm" type="submit">Attach</button>
          </form>
        </details>
      )}

      <details>
        <summary className="res-summary">Related Otobrain page</summary>
        <form action={addRelated.bind(null, itemType, itemId, path)} className="row" style={{ gap: 10, marginTop: 10, alignItems: "flex-end" }}>
          <label className="field" style={{ flex: "1 1 300px" }}>
            Page
            <select name="target" required defaultValue="">
              <option value="" disabled>Choose…</option>
              {entries.map((g) => {
                const rows = g.rows.filter((r) => !(g.type === itemType && r.id === itemId) && !relatedKeys.includes(`${g.type}:${r.id}`));
                if (!rows.length) return null;
                return (
                  <optgroup key={g.type} label={g.label}>
                    {rows.map((r) => <option key={r.id} value={`${g.type}:${r.id}`}>{r.title}</option>)}
                  </optgroup>
                );
              })}
            </select>
            <span className="hint">The link shows on both pages.</span>
          </label>
          <button className="btn btn-sm" type="submit">Link</button>
        </form>
      </details>
    </section>
  );
}

// "Cited in" list for a curriculum chapter: the library pages that use it.
export async function ChapterCitedIn({ chapterId }: { chapterId: number }) {
  const { supabase } = await getSessionProfile();
  const { data: res } = await supabase.from("resources").select("id").eq("chapter_id", chapterId);
  if (!res?.length) return null;
  const { data: links } = await supabase.from("resource_links").select("item_type, item_id").in("resource_id", res.map((r: any) => r.id));
  const names = await resolveItems(supabase, (links || []).map((l: any) => ({ type: l.item_type, id: l.item_id })));
  const items = [...names.values()];
  if (!items.length) return null;
  return (
    <div className="stack" style={{ gap: 8 }}>
      <span style={{ fontSize: 13, fontWeight: 600 }}>Used in Otobrain</span>
      <div className="row" style={{ gap: 6 }}>
        {items.map((i) => (
          <Link key={refKey(i)} className="pill" href={`${i.href}?tab=resources`}>
            <span className="muted" style={{ marginRight: 6 }}>{i.label}</span>{i.title}
          </Link>
        ))}
      </div>
    </div>
  );
}
