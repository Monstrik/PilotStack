Small Polyglot Demo: Python + Terraform + TypeScript + Vue.js

Overview
- Python: tiny Flask API returning a greeting and current server time.
- Terraform: a no-cloud, safe demo using the null provider and a local-exec to show `plan`/`apply` without needing credentials.
- Vue 3 + TypeScript (Vite): minimal SPA that calls the Python API and displays the response.

Why is Terraform here?
- Purpose: to demonstrate infrastructure-as-code basics (init/plan/apply/destroy) in a completely safe, no‑cloud setup alongside a small API and web app. It’s part of the “polyglot” idea for this repo.
- Safety: the Terraform config uses only the `null` provider with a local-exec that echoes a message. It does not touch any real infrastructure or require credentials.
- Optional: you can ignore it if you only care about the API or the web app. It’s isolated under `terraform-null/`.
- Learn more: see terraform-null/README.md for usage and details.

Project Structure
```
.
├─ python-api/
│  ├─ app.py
│  ├─ requirements.txt
│  └─ README.md
├─ terraform-null/
│  ├─ main.tf
│  └─ README.md
└─ web-vue-ts/
   ├─ index.html
   ├─ package.json
   ├─ tsconfig.json
   ├─ vite.config.ts
   └─ src/
      ├─ main.ts
      ├─ App.vue
      └─ components/HelloApi.vue
```

Quickstart
1) Python API
- Create virtualenv (optional), install dependencies, run:
```
cd python-api
python -m venv .venv
# Windows: .venv\Scripts\activate   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```
- API runs at http://127.0.0.1:5000
- Test: http://127.0.0.1:5000/api/hello?name=Junie

2) Vue + TypeScript web app (Vite)
```
cd web-vue-ts
npm install
npm run dev
```
- App runs at http://127.0.0.1:5173 by default. It will call the Python API at http://127.0.0.1:5000.
- If the API port/host differs, change `VITE_API_BASE` in `.env` (see below) or edit `src/components/HelloApi.vue`.

3) Terraform (safe, local demo)
```
cd terraform-null
terraform init
terraform plan
terraform apply -auto-approve
```
- This creates a `null_resource` that echoes a message locally. No cloud account needed.
- To destroy: `terraform destroy -auto-approve`.

Environment config for web-vue-ts
- Create `web-vue-ts/.env` if you want to override the API URL:
```
VITE_API_BASE=http://127.0.0.1:5000
```

Notes
- Keep the Flask dev server and Vite dev server running simultaneously for the full demo.
- This repo avoids external cloud resources to be safe-by-default. You can adapt the Terraform module to target a cloud provider if desired.
# PilotStack


Tracking policy
- We track only source, configuration, and documentation files.
- We do not track lockfiles or real environment files. Examples that are ignored: `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `.terraform.lock.hcl`, `Pipfile.lock`, `poetry.lock`, `.env`, `.env.local`, `.env.*.local`.
- Build outputs and caches are ignored (e.g., `node_modules/`, `dist/`, `.vite/`, `__pycache__/`, `*.pyc`, `.terraform/`, `*.tfstate`).
- Example env files like `web-vue-ts/.env.example` remain tracked.
