# Qaharman · Комикс кейіпкерлері

Санжар, Бағдат және Нұржанға бөлінген үш комикс кейіпкері туралы қазақша сайт. GitHub бойынша №6–10 зертханалық жұмыстар.

## Жылдам бастау

1. ZIP архивін толық ашып, VS Code ішіндегі **File → Open Folder** арқылы `index.html` орналасқан папканы таңдаңыз.
2. `index.html` файлын браузермен ашыңыз. Әр мұқаба жеке бетке апарады. Суреттер мен стиль интернетсіз де жүктеледі.
3. Windows жүйесінде **Ctrl+Shift+B** пернелерін басып, HTML тексеруін іске қосыңыз. Ол үшін Python 3.9 немесе жаңарақ нұсқасы қажет. Сайтты ашуға Python қажет емес.

| Топ мүшесі | Рөлі | Бет | Сурет |
| --- | --- | --- | --- |
| [Нұржан](https://github.com/Kaipnazar3523) | Диктатор | [Темір адам](nurzhan-favorite-hero.html) | [iron-man.svg](assets/iron-man.svg) |
| [Санжар](https://github.com/madarasancobekov-maker) | Қатысушы | [Бэтмен](sanzhar-favorite-hero.html) | [batman.svg](assets/batman.svg) |
| [Бағдат](https://github.com/bakdat6309) | Қатысушы | [Өрмекші адам](bagdat-favorite-hero.html) | [spider-man.svg](assets/spider-man.svg) |

Кестеде жұмыстың бөлінісі көрсетілген. Бастапқы үлгілерді топ жетекшісі өз аккаунтынан жүктеді. Әр қатысушы өз мәтінін өзгертіп, [нұсқаулықпен](CONTRIBUTING.md) жеке fork арқылы ұсына алады. Бағдат таңдаған кейіпкер оның [№6 жұмысында](https://github.com/bakdat6309/git-lab-6/blob/938dfec/spider-man-favorite-hero.html) берілген. Осы жобада оған жаңа мәтін мен дизайн дайындалды.

## Зертханалық жұмыстар

| № | Не тексеріледі | Қайдан көруге болады |
| --- | --- | --- |
| 6 | Бастапқы Git тарихы және екі HTML беті | [Бастапқы master](https://github.com/Kaipnazar3523/my-branching-repo/tree/4223ab3) · [Санжар тармағы](https://github.com/Kaipnazar3523/git-lab-6-10/pull/4) · [Бағдат тармағы](https://github.com/Kaipnazar3523/git-lab-6-10/pull/5) |
| 7 | Беттерді біріктіретін мәзір | [index.html](index.html) · [feature-update](https://github.com/Kaipnazar3523/git-lab-6-10/pull/6) |
| 8 | Тапсырмалар, Kanban, HTML тексеруі | [Issues](https://github.com/Kaipnazar3523/git-lab-6-10/issues?q=is%3Aissue) · [Жоба тақтасы](https://github.com/users/Kaipnazar3523/projects/1/views/1) · [HTML Check](.github/workflows/html-check.yml) |
| 9 | Сайтты жинау, тексеру және шартты орналастыру | [CI/CD Pipeline](https://github.com/Kaipnazar3523/git-lab-6-10/actions/workflows/ci-cd.yml) |
| 10 | Нұсқа тарихы мен релиз файлдары | [CHANGELOG.md](CHANGELOG.md) · [Releases](https://github.com/Kaipnazar3523/git-lab-6-10/releases) |

Тақтаны көруге жоба иесінің рұқсаты қажет болуы мүмкін. Мәтіндік файлдар `feature-a.txt` пен `feature-b.txt` бастапқы репозиторийден сақталған.

## Тексеру

```sh
python tools/check.py
```

Скрипт HTML тегтерінің ретін, негізгі тақырыптарды, жергілікті файлдарды, SVG құрылымын, беттер арасындағы сілтемелер мен үш GitHub профилін тексереді. GitHub Actions-та `build` сайт файлдарын жинап, сол көшірмені тексереді. `deploy` зертханалық жұмысқа сәйкес орналастыруды имитациялайды. Жобаға сыртқы сервер қажет емес.
