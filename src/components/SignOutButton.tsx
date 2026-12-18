"use client";

import { signOut } from "@/lib/auth-actions";

// Signs out and clears guides saved for offline use on this device.
export default function SignOutButton({ className = "btn btn-sm" }: { className?: string }) {
  return (
    <form
      action={signOut}
      onSubmit={() => {
        if ("caches" in window) caches.keys().then((keys) => keys.forEach((k) => caches.delete(k)));
        try { localStorage.removeItem("recent-guides"); } catch {}
      }}
    >
      <button type="submit" className={className}>Sign out</button>
    </form>
  );
}
