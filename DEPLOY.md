# Publishing the interactive portfolio

The static site is in `public/index.html`. The GitHub Actions workflow at `.github/workflows/pages.yml` uploads that directory and deploys it to GitHub Pages.

## One-time repository setting

1. Open the profile repository: https://github.com/GiTaDi-CrEaTe/GiTaDi-CrEaTe
2. Go to **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions**.
4. Save the setting.
5. Open the **Actions** tab, select **Deploy portfolio to GitHub Pages**, and rerun the latest failed run (or use **Run workflow**).

The workflow then configures the Pages artifact, uploads `public/`, and deploys it. GitHub shows the published address in **Settings → Pages** and in the deployment job's environment URL.

## Interactive features

- Search across the project cards.
- Filter projects by systems, tools, or machine-learning experiments.
- Expand cards for implementation notes.
- Switch between dark and light themes.
- Copy the GitHub handle.
- Responsive layout, keyboard-visible focus, and reduced-motion support.

The profile README remains a normal GitHub README. GitHub does not execute arbitrary JavaScript inside README content, so the actual interactive controls live on the separate Pages site.
