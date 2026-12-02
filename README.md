# 🥧 Salento Linux

Distribuzione Linux "a modo nostro", basata su **Debian 13 (trixie)** e costruita con `live-build`.
Due edizioni:

| Edizione | Desktop | Pensata per |
|---|---|---|
| **Pasticciotto** (standard) | KDE Plasma + LibreOffice, VLC, ecc. | PC moderni, uso quotidiano |
| **Tarallo** (leggera) | Xfce, niente "raccomandati" | PC vecchi o con poche risorse |

Entrambe: installer grafico **Calamares**, sfondo di default a tema (pasticciotto / taralli / tramonto sul Salento),
lingua predefinita **salentino** (cambiabile al primo avvio), e qualche extra.

## Perché Debian + live-build
Debian è stabile, ha Calamares e KDE/Xfce già pronti nei repository, e `live-build` permette di descrivere
tutta la distro come file di testo (liste di pacchetti, script, file da includere) invece di rimasterizzare a mano una ISO.
Come tutto il software libero, puoi modificarla e ridistribuirla; evita solo di spacciarla per "Debian ufficiale"
(per questo il nome è Salento Linux, "basata su Debian").

## Come costruire la ISO
Su un PC/VM con **Debian o Ubuntu**, internet e ~15 GB liberi:

```bash
sudo apt install live-build
sudo ./build.sh pasticciotto      # oppure: sudo ./build.sh tarallo
```
La ISO compare in `build-<edizione>/salento-linux-<edizione>-amd64.hybrid.iso`. Provala prima in una VM
(virt-manager/QEMU/VirtualBox) e poi, se va bene, scrivila su chiavetta.

## Cosa c'è dentro
```
build.sh                         script di build (sceglie edizione, lancia lb config/build)
artwork/                         sfondi SVG+PNG originali + genera_sfondi.py per rigenerarli
base/config/
  package-lists/common.list.chroot   pacchetti comuni (installer, firefox, zenity, firmware…)
  hooks/live/0100-salento.hook.chroot  locale, traduzioni, nome sistema, sfondo, branding Calamares
  includes.chroot/                   file copiati nel sistema:
    usr/local/bin/salento-primo-avvio   scelta lingua + sfondo + benvenuto (parte al primo login)
    usr/local/bin/salento-detto         detto salentino a caso (anche in ogni terminale nuovo)
    usr/local/bin/pausa-caffe           timer lavoro/pausa, a tema caffè leccese ☕
    usr/share/salento/detti.txt         i detti (aggiungine quanti vuoi)
    usr/share/salento/po/               traduzioni it e it@salentino
editions/pasticciotto/…          pacchetti KDE Plasma
editions/tarallo/…               pacchetti Xfce
```

## La lingua salentina: come funziona (e i suoi limiti)
Il salentino **non ha un locale ufficiale** in Linux. Soluzione adottata: il sistema usa `it_IT.UTF-8`
(date, numeri, tastiera italiani) e la variabile `LANGUAGE=it_IT@salentino:it_IT:it`, così i programmi cercano
prima le traduzioni `it@salentino` e, se mancano, cadono sull'italiano. Al primo avvio una finestra permette di
scegliere **Salentino (predefinito) / Italiano / English**.

Limiti onesti:
- Oggi sono tradotte in salentino **solo le nostre stringhe** (benvenuto, timer). Per tradurre KDE/Xfce/LibreOffice
  servono file `.po` `it@salentino` per ogni programma: lavoro da fare in comunità (es. con Weblate).
- Il selettore lingua di Calamares non può mostrare "Salentino" senza modificarne il codice; per questo la scelta
  è nel nostro primo avvio.
- **Le frasi in dialetto sono una bozza mia**: la grafia cambia da paese a paese. Fai rivedere
  `it@salentino.po` e `detti.txt` a chi lo parla davvero.

## ⚠️ Stato: NON ancora testato
Questo progetto è stato scritto senza accesso a internet, quindi **non ho potuto eseguire la build né provare la ISO**.
Verificati: sintassi degli script, caricamento/rendering degli sfondi, file delle traduzioni. Da verificare in VM:
1. che `lb build` passi (nomi dei pacchetti, opzioni di `lb config` possono variare con la versione di live-build);
2. che Calamares installi correttamente (bootloader BIOS/UEFI) e che il branding "salento" venga applicato;
3. che lo sfondo e la lingua si applichino al primo login su Plasma e su Xfce.
Se qualcosa si rompe, incolla il `build.log` e lo sistemiamo.

## Sfondi
Gli sfondi inclusi sono **illustrazioni vettoriali originali** (nessun problema di copyright).
Per usare foto vere sostituisci `pasticciotto.png`, `tarallo.png`, `salento-tramonto.png` in `artwork/`
(stessi nomi, 1920×1080 o più). Usa foto tue o con licenza compatibile (CC0, CC-BY con attribuzione, ecc.),
non foto prese a caso da internet.

## Idee per dopo
- Tema scuro "Notte della Taranta" e tema chiaro "Pietra leccese" con i colori del Salento
- Splash di avvio (Plymouth) e tema GRUB a tema
- Suoni di sistema e playlist di pizzica con musica libera/licenziata
- Calamares con slideshow di installazione sul Salento
- Più detti, proverbi e un "ce ura è?" come orologio in dialetto
- Sito e repository pubblici per tradurre insieme
