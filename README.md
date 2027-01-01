# UNDERLAYER
Static site. No build step and no dependencies to install.

Preview: `python3 -m http.server` in this folder, then open http://localhost:8000
Deploy: upload this folder to Vercel (or drag it into vercel.com/new).

Before launch
1. Contact form: opens WhatsApp (+92 370 1109541) with the inquiry pre-filled. No setup or backend needed.
2. Domain: once chosen, run `python3 set_domain.py https://yourdomain.com` in this folder, then deploy. Run again if it changes.

Projects and services are edited in index.html (`const P`). Original videos are in ../source-videos (do not deploy).
