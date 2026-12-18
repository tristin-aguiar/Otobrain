import { revalidatePath } from "next/cache";
import { cookies } from "next/headers";
import Link from "next/link";
import { getSessionProfile } from "@/lib/supabase/server";
import ThemeToggle from "@/components/ThemeToggle";
import SignOutButton from "@/components/SignOutButton";

async function save(formData: FormData) {
  "use server";
  const { supabase, user, isAdmin } = await getSessionProfile();
  if (!user) return;
  const raw = String(formData.get("pgy") ?? "");
  const pgy = raw === "" ? null : Number(raw);
  const update: Record<string, unknown> = { display_name: String(formData.get("display_name") || ""), pgy };
  // Only an admin can set a program (the database enforces this too).
  const program = String(formData.get("program") || "").trim();
  if (isAdmin && program) update.program = program;
  await supabase.from("profiles").update(update).eq("id", user.id);
  revalidatePath("/", "layout");
}

export default async function AccountPage() {
  const { user, profile, isAdmin } = await getSessionProfile();
  const theme = (await cookies()).get("theme")?.value === "dark" ? "dark" : "light";
  return (
    <>
      <header className="stack" style={{ gap: 6 }}>
        <span className="eyebrow">{user?.email}</span>
        <h1 className="page-title">Account</h1>
      </header>
      <form action={save} className="card" style={{ maxWidth: 560, gap: 14 }}>
        <label className="field">
          Name
          <input name="display_name" defaultValue={profile?.display_name ?? ""} />
        </label>
        <label className="field">
          Program
          <input name="program" defaultValue={profile?.program ?? ""} placeholder="e.g. MCW Otolaryngology" disabled={!isAdmin} />
          <span className="hint">{isAdmin ? "Program-only posts are shown based on this." : profile?.program ? "Program-only posts are shown based on this. Ask the site admin to change it." : "Ask the site admin to add your program. Program-only posts appear once it is set."}</span>
        </label>
        <label className="field">
          Training level
          <select name="pgy" defaultValue={profile?.pgy ?? ""}>
            <option value="">Not set</option>
            <option value={0}>Medical student</option>
            {[1, 2, 3, 4, 5, 6, 7].map((n) => (
              <option key={n} value={n}>PGY-{n}</option>
            ))}
          </select>
        </label>
        <div>
          <button className="btn btn-primary" type="submit">Save</button>
        </div>
      </form>
      {/* On phones the sidebar is hidden, so these live here too. */}
      <section className="card show-sm" style={{ maxWidth: 560, gap: 12 }} aria-label="Settings">
        <ThemeToggle initial={theme} />
        {isAdmin && (
          <div className="row">
            <Link className="btn btn-sm" href="/admin/import-guides">Import guides</Link>
            <Link className="btn btn-sm" href="/curriculum/import">Import chapters</Link>
          </div>
        )}
        <SignOutButton className="btn" />
      </section>
    </>
  );
}
