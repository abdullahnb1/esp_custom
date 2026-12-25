# little daisies HAT rev A - ROMER

## Türkçe

Kart iki yüzlü dizilecek: üstte 111, altta 103 SMD parça; ayrıca elle lehimlenecek 18 delikli (THT) parça var.

| Dosya | İçerik |
| --- | --- |
| `little_daisies_hat-bom-romer.csv` | malzeme listesi, 86 satır, 232 parça |
| `little_daisies_hat-placement-romer.csv` | SMD dizgi listesi (koordinat, açı, 1 numaralı pad'in yeri) |
| `little_daisies_hat-placement-romer.pdf` | yerleşim çizimi, A3, üst ve alt yüz |
| `little_daisies_hat-gerbers.zip` | Gerber ve delik dosyaları; elek (stencil) için F_Paste ve B_Paste |

**Önemli**

1. **Önce üst yüzü, en son alt yüzü lehimleyin.** Ağır parçalar (L1, C19, C20, C62) alt yüzde.
2. Yön için çizim esastır: kırmızı **+** artı kutup, kırmızı **çizgi** katot, kırmızı **nokta** 1 numaralı bacak. Listede "Pad 1 X/Y" sütunları aynı yeri verir. Açı ile çizim uyuşmazsa lütfen sorun.
3. Koordinatlar mm'dir ve Gerber dosyalarıyla aynıdır. Açılar KiCad açısıdır: saat yönünün tersine artı, iki yüz için de **üstten** bakışla. Orta nokta pad'lerin ortasıdır; U3, U4, J1, SW4 ve SW5'te gövdenin ortası değildir.
4. U4'ün beş bacağı ve arka metali tam lehimlenmeli. **4 numaralı bacak açık kalırsa kart yanar.**
5. U3, U4, U8, U10, U11 ve U13'ün altındaki metal alan da lehimlenmeli.
6. DISP1 için yalnızca konnektörü (Hirose FH19SC-15S-0.5SH(09)) lehimleyin. Ekran fırından sonra elle takılır.
7. J13 (2x20 soket) **alt** yüze takılır, diğer THT parçalar üst yüze.
8. U3 yalnızca ESP32-S3-WROOM-1-**N16** (veya N8) olmalı. R8 ile biten tipler uymaz.
9. Lütfen listede yazmayan bir muadili sormadan kullanmayın.
10. Lütfen önce bir kart yapıp iki yüzünün fotoğrafını gönderin.

**Sorularımız:** Makineniz için kenar payı (panel) gerekiyor mu? Elekleri siz mi yaptırırsınız? Listedeki parçalardan hangileri stoğunuzda var?

## English

Both sides carry parts: 111 SMD on the top, 103 on the bottom, and 18 through-hole parts soldered by hand.

1. **Solder the top side first and the bottom side last.** The heavy parts (L1, C19, C20, C62) are on the bottom.
2. The drawing decides the direction: red **+** plus pole, red **bar** cathode, red **dot** pin 1. The columns "Pad 1 X/Y" of the list give the same place. If angle and drawing do not agree, please ask.
3. Coordinates are in mm and the same as in the Gerber files. Angles are KiCad angles: counterclockwise, seen from the **top** for both sides. The middle point is the middle of the pads; for U3, U4, J1, SW4 and SW5 that is not the middle of the body.
4. All five pins and the tab of U4 must be soldered. **An open pin 4 destroys the board.**
5. The metal areas below U3, U4, U8, U10, U11 and U13 must be soldered too.
6. DISP1: solder only the connector (Hirose FH19SC-15S-0.5SH(09)). The display is plugged in by hand after the oven.
7. J13 (2x20 socket) goes on the **bottom** side, all other through-hole parts on the top side.
8. U3 must be ESP32-S3-WROOM-1-**N16** (or N8). Types that end with R8 do not fit.
9. Please use no substitute that is not in the list without asking.
10. Please make one board first and send photos of both sides.

Fiducials (mm): top FID1 (121.900, -94.300), FID2 (181.900, -100.900), FID3 (181.500, -65.000); bottom FID4 (107.600, -97.600), FID5 (179.300, -100.300), FID6 (116.600, -60.900).

**Our questions:** Does your machine need rails (a panel)? Do you order the stencils? Which parts of the list do you have in stock?
