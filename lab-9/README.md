# №9 · CI/CD Pipeline

[Барлық орындалулар](https://github.com/Kaipnazar3523/git-lab-6-10/actions/workflows/ci-cd.yml) · [№9 жұмыстың нәтижесі](https://github.com/Kaipnazar3523/git-lab-6-10/actions/runs/49984131975) · [Workflow](../.github/workflows/ci-cd.yml)

| Кезең | Міндет |
| --- | --- |
| [build](https://github.com/Kaipnazar3523/git-lab-6-10/actions/runs/49984131975/job/154072065693) | Галереяны, үш кейіпкерді, стильді, JavaScript пен SVG суреттерді `dist` папкасына жинайды |
| test | `python3 tools/check.py dist` арқылы төрт HTML бетін, сілтемелерін және сайтқа кіретін файлдар тізімін тексереді |
| [deploy](https://github.com/Kaipnazar3523/git-lab-6-10/actions/runs/49984131975/job/154072106199) | Build сәтті өткеннен кейін орналастыруды имитациялайды |

Workflow `master` тармағына push немесе Pull Request жасалғанда және `v*` тегтері жіберілгенде орындалады. [ci-cd.yml](ci-cd.yml) — осы папкадағы көшірмесі.

## Орындалу дәлелі

Төменде №9 жұмысты алғаш тапсырған кездегі 11 секундтық орындалу көрсетілген. Кейін checkout жаңартылып, сайтқа жиналатын файлдар комикс галереясымен шектелді.

![GitHub Actions · build және deploy сәтті орындалды](ci-cd.jpeg)
