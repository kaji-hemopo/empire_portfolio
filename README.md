# Empire Portfolio Public Repo - Full Manual Deploy Checklist

**FREE-TIER PRIORITY (No AWS Creds Needed)**
- **Railway:** Hobby free, GitHub auto-deploy FastAPI/Docker. No CC. 512MB RAM, spins down inactive OK for demos.
- **Render:** Free Web Service 750h/mo. Python/FastAPI native. Auto-deploys from GitHub.
- **Fly.io:** Free 3x256MB VMs (always-on), Docker. CC signup.
- **Vercel:** Free serverless Python/FastAPI. Cold starts, great for APIs.

Run `./outputs/multi_deploy.sh [railway|render|fly|vercel|ngrok]` for provider-specific checklists.

Update `index.html` + `assets/` with live URLs/screenshots post-deploy.

Static GitHub Pages site in `index.html`.  
Prototypes copied to `prototypes/` for full repo showcase (code-heavy; optional for light site).  
Assets: Add real screenshots post-local/EC2 deploys.  

## Full Manual Deploy Checklist

### Free-Tier Deploys (Enhanced - No AWS Creds)
**Top Choice: Railway/Render (5min GitHub signup+deploy).**

**Railway:**
- Signup: GitHub OAuth (no CC).
- `railway new` in prototype dir → auto-detects FastAPI → deploy on git push.
- Limits: Hobby free ($5/mo credits equiv), suitable for demos.

**Render:**
- New Web Service > GitHub repo > Python > Build: `pip install -r requirements.txt` | Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
- Free 750h/mo, TLS, auto-deploys.

**Fly.io:**
- `fly launch` (Dockerfile) → free small VMs.

**Vercel:**
- Serverless Python runtime, vercel.json config.

**Ngrok:** Local instant.

- **Railway (Recommended - No CC):** GitHub connect > railway up (FastAPI/Docker). Free hobby, auto-deploys. Docs: https://docs.railway.com/guides/fastapi
- **Render:** New Web Service > GitHub > Python/Docker. Free 750h/mo, spins down inactive. Docs: https://render.com/docs/deploy-fastapi
- **Fly.io:** fly launch/deploy (Dockerfile). Free 3x small VMs always-on (CC?). Docs: https://fly.io/docs/python/frameworks/fastapi/
- **Vercel:** Import repo, vercel.json for Python. Serverless, cold starts. Docs: https://vercel.com/docs/frameworks/backend/fastapi

Run: `./outputs/multi_deploy.sh [railway|render|fly|vercel|ngrok]` for checklists/scripts. **Tested dry-run: Syntax OK.**

Update `index.html` + assets/ with live URLs post-deploy.

### 1. GitHub Pages (Portfolio Site)
1. `cd outputs/empire_portfolio_public`
2. `git init`
3. `git add .`
4. `git commit -m \"Initial Empire Portfolio v1.0 - Demos Ready\"`
5. Create public GitHub repo: `empire-portfolio` (or similar)
6. `git remote add origin https://github.com/YOUR_USERNAME/empire-portfolio.git`
7. `git branch -M main`
8. `git push -u origin main`
9. GitHub Repo Settings > Pages > Source: Deploy from branch `main` > `/ (root)`
10. Site live at `https://YOUR_USERNAME.github.io/empire-portfolio/` (5-10min)

### 2. Local Demos (Ngrok for Public URLs)
1. Install ngrok: `brew install ngrok/ngrok/ngrok`
2. Backend Demo: `cd outputs/backend_demo && uvicorn main:app --host 0.0.0.0 --port 8000`
3. Terminal 2: `ngrok http 8000` → Copy public URL (e.g., https://abc.ngrok.io)
4. Update `index.html` + portfolio READMEs with URL
5. Repeat for digital_products_demo: `python demo_localizer.py` (port 5000?)

### 3. AWS Free Tier EC2 (Optional - Creds Needed)
**Pre-reqs:** AWS CLI configured (`aws configure`), keypair created (e.g., empire-key.pem)
1. `cd outputs && chmod +x ec2_deploy.sh`
2. Edit `ec2_deploy.sh`: Update AMI_ID (ap-northeast-1), KEY_NAME, repo URL (git clone YOUR_REPO)
3. `./ec2_deploy.sh`
4. SSH to EC2 IP: Check services (docker ps, terraform outputs)
5. Update portfolio `index.html` with EC2 IP:80/8000 URLs + screenshots

### 4. Screenshots (Local/EC2)
- Run demos locally/EC2
- Browser inspect → Screenshot key screens (Terraform plan, API Swagger, Localization output)
- Save to `assets/` (PNG <1MB): terraform-plan.png, backend-api.png, localizer-demo.png
- Commit/push to GitHub Pages

### 5. Profiles (Lancers.jp / Upwork)
See `../profile_templates.md` for optimized copy-paste templates.
- Link portfolio GitHub Pages URL in profiles
- Upload demo screenshots

### 6. Telemetry Update (Coord w/ Ito)
- Push portfolio summary to telemetry repo: https://kaji-hemopo.github.io/telemetry/
- New section: Empire Portfolio Live (URLs, tickets: $500-$70k)

### 7. Post-Deploy Validation
- Test all demo URLs
- Update `market_sweep_report.md` + ledger with live links
- **Await Jackson approval before any outreach/profiles.**

**Status:** GIT/EC2 DEPLOY READY. Prototypes copied (+ LINE Bot demo). Screenshots pending manual runs. Dry-run: ec2_deploy.sh syntax OK.

**Next:** Jackson: Review `outputs/empire_portfolio_public/`, provide AWS creds/repo for deploys."
</xai:function_call >

<xai:function_call name="edit">
<parameter name="path">outputs/empire_portfolio_public/index.html# empire_portfolio
