# Әр қатысушының GitHub-тағы жұмысы

Негізгі репозиторий — [Kaipnazar3523/git-lab-6-10](https://github.com/Kaipnazar3523/git-lab-6-10). Негізгі тармақ — `master`. Әркім өз GitHub аккаунтын және Git-те өз аты мен поштасын қолданады.

## 1. Өз тапсырмаңызды ашыңыз

Негізгі репозиторийде **Issues → New issue** арқылы өз бетіңізге арналған бір тапсырма ашыңыз. Тақырыпқа кейіпкердің атын, сипаттамаға өзгеретін файлды, мерзімді және тексеру шартын енгізіңіз. Нөмірін сақтап алыңыз.

| Қатысушы | Файл | Өзгеріс мысалы |
| --- | --- | --- |
| Санжар | `sanzhar-favorite-hero.html` | «Бэтменнің құралдары» бөлімінде бір құралын және оның қызметін сипаттау |
| Бағдат | `bagdat-favorite-hero.html` | «Өрмекші адамның қабілеттері» бөлімінде екі қабілетін мысалмен түсіндіру |

Дайын үлгідегі «Маған несімен ұнайды?» мәтінін өз ойыңызбен толықтырыңыз. Беттер негізгі тармақта бар, сондықтан жаңа бөліктің өзгерісі Pull Request ішінде көрінеді.

## 2. Fork алыңыз

Негізгі репозиторийде **Fork → Create fork** басыңыз. VS Code терминалында тек өзіңізге арналған блокты орындаңыз.

### Санжар

```sh
git clone https://github.com/madarasancobekov-maker/git-lab-6-10.git
cd git-lab-6-10
git remote add upstream https://github.com/Kaipnazar3523/git-lab-6-10.git
git checkout master
git pull --ff-only upstream master
git checkout -b sanzhar-tools
code .
```

### Бағдат

```sh
git clone https://github.com/bakdat6309/git-lab-6-10.git
cd git-lab-6-10
git remote add upstream https://github.com/Kaipnazar3523/git-lab-6-10.git
git checkout master
git pull --ff-only upstream master
git checkout -b bagdat-powers
code .
```

## 3. Өз файлыңызды өзгертіп, тексеріңіз

`git remote -v` командасында `origin` өз форкыңызды, `upstream` Нұржанның репозиторийін көрсетуі тиіс. Өз бетіңізді сақтап, браузерден ашыңыз. Басты бетке қайту сілтемесін тексеріңіз.

```sh
git branch
git status
git diff
python tools/check.py
```

**Санжар** өз өзгерісін мына командалармен жібереді.

```sh
git add sanzhar-favorite-hero.html
git commit -m "Бэтменнің құралдары туралы бөлім қосылды"
git push -u origin sanzhar-tools
```

**Бағдат** өз өзгерісін мына командалармен жібереді.

```sh
git add bagdat-favorite-hero.html
git commit -m "Өрмекші адамның қабілеттері сипатталды"
git push -u origin bagdat-powers
```

## 4. Pull Request және тексеру

1. Өз форкыңызда **Compare & pull request** басыңыз. Мақсат ретінде `Kaipnazar3523/git-lab-6-10` репозиторийінің `master` тармағын таңдаңыз.
2. Сипаттамаға өзгерісті және `Closes #X` жазыңыз. X орнына бірінші қадамда ашқан Issue нөмірін қойыңыз.
3. Нұржан Issue-ды жобаға қосады, мерзімін, орындаушысы мен белгісін тексереді. Бағандарды ретімен қолданыңыз — **To Do → In Progress → Review → Done**.
4. Нұржан **Files changed** арқылы файл атауын, HTML тегтерін, мазмұнын және сілтемелерді тексереді. Бірінші рет форктан жіберілген workflow үшін іске қосуды растау қажет болуы мүмкін. Жасыл тексеруден кейін **Merge pull request** басады.
5. Біріктірілген соң өз форкыңыздағы жұмыс тармағын жоюға болады. Негізгі тармақты жаңартыңыз.

Қақтығыс пайда болса, өз жұмыс тармағыңызда келесі командаларды орындаңыз.

```sh
git fetch upstream
git merge upstream/master
```

VS Code ішінен қақтығыс жолдарын түзетіп, өз HTML файлыңызды `git add` арқылы қосыңыз. Содан соң `git commit -m "Қақтығыс түзетілді"` және `git push` орындаңыз.
