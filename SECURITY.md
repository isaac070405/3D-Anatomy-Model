# Security Policy

## Scope

The project is a static web page. It has no server, no accounts and no stored user data. Notes and the Chinese label setting stay in the browser (`localStorage`).

## Supported version

Only the latest commit on `main`, which is what GitHub Pages serves.

## Report a vulnerability

Use GitHub's private vulnerability reporting under the Security tab of the repository. Do not open a public issue for a vulnerability. Include the page URL, the steps and the browser. A first reply is expected within 7 days.

## Notes

- The page loads three.js 0.184.0 from `Anatomical 3D Model/vendor/three/`, so it makes no request to a third-party host. To update it, copy the same files from a newer npm release of `three` (see `vendor/three/LICENSE`) and change the version in `THIRD_PARTY_NOTICES.md`.
- The model is a teaching aid and is not for clinical use.
