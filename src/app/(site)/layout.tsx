import { redirect } from "next/navigation";
import { cookies } from "next/headers";
import Sidebar from "@/components/Sidebar";
import TabBar from "@/components/TabBar";
import { getSessionProfile } from "@/lib/supabase/server";
import { hiddenLibrarySections } from "@/lib/library-visibility";


export default async function SiteLayout({ children }: { children: React.ReactNode }) {
  const { supabase, user, profile, isAdmin } = await getSessionProfile();
  if (!user) redirect("/login");
  const theme = (await cookies()).get("theme")?.value === "dark" ? "dark" : "light";
  const hidden = await hiddenLibrarySections(supabase, isAdmin);
  return (
    <div className="shell">
      <a href="#main" className="skip-link">Skip to content</a>
      <Sidebar
        name={profile?.display_name || user.email || "Account"}
        program={profile?.program ?? null}
        isAdmin={isAdmin}
        theme={theme}
        hiddenSections={hidden}
      />
      <main className="main" id="main">{children}</main>
      <TabBar isAdmin={isAdmin} />
    </div>
  );
}
