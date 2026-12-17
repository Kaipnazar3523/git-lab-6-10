# Бағдат · Өрмекші адамның қабілеттері

[№13 тапсырма](https://github.com/Kaipnazar3523/git-lab-6-10/issues/13) · [bakdat6309](https://github.com/bakdat6309)

1. [git-lab-6-10 көшірмесін жасаңыз](https://github.com/Kaipnazar3523/git-lab-6-10/fork). Иесі — `bakdat6309`. Форк бар болса, **Sync fork → Update branch** басыңыз.
2. [№8 бойынша өз Issue-ыңызды ашыңыз](https://github.com/Kaipnazar3523/git-lab-6-10/issues/new?title=%D0%91%D0%B0%D2%93%D0%B4%D0%B0%D1%82+%C2%B7+%D3%A8%D1%80%D0%BC%D0%B5%D0%BA%D1%88%D1%96+%D0%B0%D0%B4%D0%B0%D0%BC+%D0%B1%D0%B5%D1%82%D1%96%D0%BD%D0%B4%D0%B5%D0%B3%D1%96+%D1%81%D2%B1%D1%80%D0%B0%D2%9B%D1%82%D1%8B+%D1%82%D0%B5%D0%BA%D1%81%D0%B5%D1%80%D1%83&body=%23%23%23+%D0%9C%D1%96%D0%BD%D0%B4%D0%B5%D1%82%0A%D3%A8%D1%80%D0%BC%D0%B5%D0%BA%D1%88%D1%96+%D0%B0%D0%B4%D0%B0%D0%BC+%D0%B1%D0%B5%D1%82%D1%96%D0%BD%D0%B5+%D0%B0%D1%88%D1%8B%D0%BB%D0%B0%D1%82%D1%8B%D0%BD+%D1%81%D2%B1%D1%80%D0%B0%D2%9B+%D2%9B%D0%BE%D1%81%D1%8B%D0%BF%2C+%D0%BF%D0%B5%D1%80%D0%BD%D0%B5%D1%82%D0%B0%D2%9B%D1%82%D0%B0%D0%BC%D0%B5%D0%BD+%D1%82%D0%B5%D0%BA%D1%81%D0%B5%D1%80%D1%83.%0A%0A%23%23%23+%D0%A4%D0%B0%D0%B9%D0%BB%0A%60lab-7%2Fbagdat-favorite-hero.html%60%0A%0A%23%23%23+%D2%9A%D0%B0%D0%B1%D1%8B%D0%BB%D0%B4%D0%B0%D1%83+%D1%88%D0%B0%D1%80%D1%82%D1%8B%0A%D0%A1%D2%B1%D1%80%D0%B0%D2%9B%D1%82%D1%8B+Tab+%D0%B0%D1%80%D2%9B%D1%8B%D0%BB%D1%8B+%D1%82%D0%B0%D2%A3%D0%B4%D0%B0%D0%BF%2C+Enter+%D0%B0%D1%80%D2%9B%D1%8B%D0%BB%D1%8B+%D0%B0%D1%88%D1%83%D2%93%D0%B0+%D0%B1%D0%BE%D0%BB%D0%B0%D0%B4%D1%8B.%0A%0A%23%23%23+%D0%9C%D0%B5%D1%80%D0%B7%D1%96%D0%BC%D1%96%0A17.12.2026). Нөмірін сақтаңыз.
3. [Өз форкыңыздағы файлды өңдеңіз](https://github.com/bakdat6309/git-lab-6-10/edit/master/lab-7/bagdat-favorite-hero.html). «Маған несімен ұнайды?» тақырыбының алдына үлгіні қосып, сұрақ пен жауапты өз сөзіңізбен өңдеңіз.

```html
        <h2>Өрмекші адамның қабілеттері</h2>
        <details class="fact">
          <summary>Питер қауіпті қалай сезеді?</summary>
          <p>Өрмекші сезімі оған қауіп төнгенін алдын ала білдіреді. Ол кенеттен ұшып келген заттан жалтарып үлгереді.</p>
        </details>
```

4. **Commit changes** арқылы жаңа `bagdat-powers` тармағына сақтаңыз.
5. [Pull Request ашыңыз](https://github.com/Kaipnazar3523/git-lab-6-10/compare/master...bakdat6309:git-lab-6-10:bagdat-powers?expand=1&title=%D3%A8%D1%80%D0%BC%D0%B5%D0%BA%D1%88%D1%96+%D0%B0%D0%B4%D0%B0%D0%BC%D0%BD%D1%8B%D2%A3+%D2%9B%D0%B0%D0%B1%D1%96%D0%BB%D0%B5%D1%82%D1%82%D0%B5%D1%80%D1%96&body=Closes%20%2313). Мақсатты тармақ — `Kaipnazar3523/git-lab-6-10:master`. Сипаттамаға `Closes #13` және бөлек жолға `Closes #X` жазыңыз. X орнына өз Issue нөміріңізді қойыңыз.
6. Нұржан біріктірген соң **Sync fork → Update branch** басыңыз. [Коммиттерді тексеріңіз](https://github.com/Kaipnazar3523/git-lab-6-10/commits/master/?author=bakdat6309).

## VS Code арқылы орындау

Браузерде файлды өңдеудің орнына мына командаларды жаңа папкада орындауға болады.

```sh
git clone https://github.com/bakdat6309/git-lab-6-10.git
cd git-lab-6-10
git remote add upstream https://github.com/Kaipnazar3523/git-lab-6-10.git
git fetch upstream
git switch -c bagdat-powers upstream/master
git apply team/bagdat.patch
code .
```

Сұрақ пен жауабыңызды өңдеп, сақтаңыз. Содан соң төмендегі командаларды орындап, жоғарыдағы 5-қадамға өтіңіз.

```sh
git status
git diff
python -X utf8 tools/check.py
git add lab-7/bagdat-favorite-hero.html
git commit -m "Өрмекші адамның қабілеттері туралы сұрақ қосылды"
git push -u origin bagdat-powers
```
