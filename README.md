# Baab-ul-Ilm website

Free hosting on GitHub Pages. The Latest News section refreshes from Instagram (@baabulilm_leeds) automatically every morning.

## One-time setup (about 15 minutes)

1. **Create a GitHub account** at github.com, if you don't have one. A free account is enough.
2. **Create a repository.** Click + then New repository, name it `baabulilm-website`, set it to **Public**, and click Create.
3. **Upload the files.** On the new repository page, click "uploading an existing file". Drag in **everything inside this folder**, including the hidden `.github` folder and the `.nojekyll` file, then click Commit changes.
   - On a Mac, press Cmd + Shift + . in Finder to show hidden files.
   - If the `.github` folder won't upload by dragging, create it by hand: Add file, then Create new file, then type `.github/workflows/deploy.yml` as the name and paste in the contents of that file.
4. **Turn on Pages.** Go to Settings, then Pages. Under Source, choose **GitHub Actions**.
5. **Add your Instagram token** (it stays private). Go to Settings, then Secrets and variables, then Actions, then New repository secret.
   - Name: `INSTAGRAM_TOKEN`
   - Value: your long-lived Instagram token. It should only have the `instagram_business_basic` permission.
6. **Publish.** Go to the Actions tab, open Publish website, and click **Run workflow**. After a minute or two the site is live at
   `https://YOUR-GITHUB-NAME.github.io/baabulilm-website/`

## Using your own domain (optional)

To use an address like `baabulilm.co.uk`, go to Settings, then Pages, then Custom domain, and enter the domain. Then add the DNS records GitHub shows you at your domain provider. HTTPS is free.

## How the news updates

Every day at about 05:17 UTC, GitHub runs `scripts/update_news.py`. It fetches the latest 4 posts (photo, first line of the caption as the title, date and link) and republishes the site. If Instagram can't be reached, the site still publishes and shows the built-in news. Every time you change a file, the site republishes too.

**Token expiry:** Instagram long-lived tokens last 60 days. The script asks Instagram to extend the token on each run. If the news stops updating, generate a new token and paste it into the `INSTAGRAM_TOKEN` secret (step 5).

## Editing

Edit `index.html` on GitHub by clicking the file, then the pencil icon. The site republishes automatically. Settings at the top of the script section:
- `DONATE_URL`: the Give A Little donation page
- `MEMBER_WA`: the WhatsApp number all the forms send to (447813037441)
- `HIJRI_ADJ`: shifts the Islamic date if it needs to match the UK moon sighting
