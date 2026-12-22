// Same shell as the rest of the site, but outside its loading.tsx. With that
// loading screen in place, Next sometimes kept showing the old page after a
// save, so a new entry looked lost until a reload.
export { default } from "../(site)/layout";
