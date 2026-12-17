# №8 · GitHub Issues, Projects және HTML Check

[Kanban тақтасы](https://github.com/users/Kaipnazar3523/projects/1/views/1) · [Барлық тапсырмалар](https://github.com/Kaipnazar3523/git-lab-6-10/issues?q=is%3Aissue) · [HTML Check](https://github.com/Kaipnazar3523/git-lab-6-10/actions/workflows/html-check.yml)

## Тапсырмалар мен нәтижелер

| Issue | Міндет | Нәтиже |
| --- | --- | --- |
| [№1](https://github.com/Kaipnazar3523/git-lab-6-10/issues/1) | Топ тізімі мен профильдер | [PR №7](https://github.com/Kaipnazar3523/git-lab-6-10/pull/7) |
| [№2](https://github.com/Kaipnazar3523/git-lab-6-10/issues/2) | HTML мен сілтемелерді тексеру | [PR №8](https://github.com/Kaipnazar3523/git-lab-6-10/pull/8) |
| [№3](https://github.com/Kaipnazar3523/git-lab-6-10/issues/3) | VS Code нұсқаулығы | [PR №9](https://github.com/Kaipnazar3523/git-lab-6-10/pull/9) |
| [№11](https://github.com/Kaipnazar3523/git-lab-6-10/issues/11) | Нұржан · Жоба құрылымы мен галерея сүзгісі | [PR №14](https://github.com/Kaipnazar3523/git-lab-6-10/pull/14) |
| [№12](https://github.com/Kaipnazar3523/git-lab-6-10/issues/12) | Санжар · Бэтменнің құралдары | [Тапсырма күйі](https://github.com/Kaipnazar3523/git-lab-6-10/issues/12) |
| [№13](https://github.com/Kaipnazar3523/git-lab-6-10/issues/13) | Бағдат · Өрмекші адамның қабілеттері | [Тапсырма күйі](https://github.com/Kaipnazar3523/git-lab-6-10/issues/13) |

Тақтада тапсырмалар **To Do → In Progress → Review → Done** ретімен өтеді. [Алғашқы үш тапсырманың скриншоты](kanban.jpeg) да сақталған.

![Топтың алты тапсырмасы](team-kanban.jpeg)

## Автоматты тексеру

№2 тапсырмаға жеке тармақ жасалды. PR сипаттамасына `Closes #2` қосылды. [Тексеру сәтті өткеннен](https://github.com/Kaipnazar3523/git-lab-6-10/actions/runs/49983241726) кейін өзгерістер біріктірілді.

[Жұмыс істейтін workflow](../.github/workflows/html-check.yml) әр push пен pull request кезінде [тексеру скриптін](../tools/check.py) орындайды. [Осы папкадағы нұсқа](html-check.yml) — соның көшірмесі.
