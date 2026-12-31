#!/usr/bin/env python3
"""Archive explicitly redistributable PDFs only. Run from the repository root."""
import hashlib,json,pathlib,subprocess,tempfile
from datetime import datetime,timezone
root=pathlib.Path(__file__).resolve().parent
folder=root/"assets"
folder.mkdir(exist_ok=True)
specs=[{"bookId":29,"name":"reminiscences-of-a-stock-operator-1923-en.pdf","url":"https://upload.wikimedia.org/wikipedia/commons/d/db/Reminiscences_of_a_Stock_Operator.pdf","license":"Public domain (1923 US original edition)","licenseSource":"https://commons.wikimedia.org/wiki/File:Reminiscences_of_a_Stock_Operator.pdf","lang":"英文","expectedPages":328}]
manifest=[]
for spec in specs:
    path=folder/spec["name"]
    temp=path.with_suffix(".pdf.part")
    try:
        if not path.exists():
            subprocess.run(["curl","--fail","--location","--retry","3","--max-time","180","--user-agent","CommodityResearchReader/1.0 (public-domain book preservation)","--output",str(temp),spec["url"]],check=True)
        else:
            temp.write_bytes(path.read_bytes())
        content=temp.read_bytes()
        if not content.startswith(b"%PDF-") or len(content)<100000:
            raise ValueError("not a complete PDF")
        info=subprocess.check_output(["pdfinfo",str(temp)],text=True)
        pages=int(next(x.split(":",1)[1].strip() for x in info.splitlines() if x.startswith("Pages:")))
        if pages!=spec["expectedPages"]:raise ValueError(f"page count mismatch: {pages}")
        temp.replace(path)
        manifest.append({"bookId":spec["bookId"],"path":"assets/"+spec["name"],"lang":spec["lang"],"status":"verified","source":spec["url"],"license":spec["license"],"licenseSource":spec["licenseSource"],"pages":pages,"bytes":len(content),"sha256":hashlib.sha256(content).hexdigest()})
    finally:
        temp.unlink(missing_ok=True)
(folder/"manifest.json").write_text(json.dumps({"version":1,"updated":datetime.now(timezone.utc).isoformat(),"assets":manifest},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(manifest,ensure_ascii=False))
