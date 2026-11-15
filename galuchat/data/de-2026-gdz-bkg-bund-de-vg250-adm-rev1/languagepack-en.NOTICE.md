# de-2026-gdz-bkg-bund-de-vg250-adm-languagepack-en NOTICE

本パッケージは、`de-2026-gdz-bkg-bund-de-vg250-adm-rev1.zip`内の`germany_vg250_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### BKG Verwaltungsgebiete 1:250 000 VG250

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Verwaltungsgebiete 1:250 000, Stand 01.01.（VG250 01.01.）。行政区域の面レイヤと行政階層の対応表。 |
| 入力バージョン・基準時点 | Stand 01.01.2026。原典ZIP名は`vg250_01-01.utm32s.shape.ebenen.zip`。 |
| 提供者・権利者 | Bundesamt für Kartographie und Geodäsie（BKG）。行政キー等の上流提供者は、下記の原典指定のDatenquellen一覧による。 |
| 取得日 | 正確な取得日は未記録。最終データ取得年は2026。 |
| 取得元 | 公式カタログ：[https://gdz.bkg.bund.de/index.php/default/open-data/verwaltungsgebiete-1-250-000-stand-01-01-vg250-01-01.html](https://gdz.bkg.bund.de/index.php/default/open-data/verwaltungsgebiete-1-250-000-stand-01-01-vg250-01-01.html)。直接配布先：[https://daten.gdz.bkg.bund.de/produkte/vg/vg250_ebenen_0101/aktuell/vg250_01-01.utm32s.shape.ebenen.zip](https://daten.gdz.bkg.bund.de/produkte/vg/vg250_ebenen_0101/aktuell/vg250_01-01.utm32s.shape.ebenen.zip)。 |
| ライセンス・利用条件 | Datenlizenz Deutschland – Namensnennung – Version 2.0（`dl-de/by-2-0`）。ライセンス本文：[https://www.govdata.de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0)。VG250固有の利用条件・出典表示：[https://sgx.geodatenzentrum.de/web_public/gdz/lizenz/deu/nutzungsbedingungen_vg250.pdf](https://sgx.geodatenzentrum.de/web_public/gdz/lizenz/deu/nutzungsbedingungen_vg250.pdf)。 |
| 再配布条件 | 商用・非商用の利用、複製、加工、結合および第三者への提供が認められる。原典が定める提供者名、ライセンス表示と本文への参照、データセットへの参照および加工表示を維持する。公開・外部利用ではBKG指定の出典表示とDatenquellenへの参照を明瞭に表示する。 |

> © [BKG](https://www.bkg.bund.de) 2026 [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0), Datenquellen: [https://sgx.geodatenzentrum.de/web_public/gdz/datenquellen/datenquellen_vg_nuts.pdf](https://sgx.geodatenzentrum.de/web_public/gdz/datenquellen/datenquellen_vg_nuts.pdf)
>
> Derived and processed by Galuchat. Not endorsed by BKG.

## 本言語パックでの加工

基準辞書のラテン文字による表示（原典名称および既存の補完表示）を引き継ぎ、固定した文字対応表でASCII表示へ変換した。
コード順・所属・スロット・識別属性・空文字を維持して通常形式GisWordBookを再構成し、
原文と結果の対照表、変換規則を作成した。正式な英語名への翻訳や別区域の名称補完は行っていない。
原典の帰属・利用条件と、上記の既存加工履歴およびこの追加加工表示を再配布時も維持すること。

## 文字変換規則の参考データ

Unicode, Inc., [CLDR 48 Latin-ASCII](https://github.com/unicode-org/cldr/blob/release-48/common/transforms/Latin-ASCII.xml)。
Copyright © 1991-2013 Unicode, Inc. / Copyright © 2004-2025 Unicode, Inc.
本対象に必要な文字対応を選び、発音記号除去の結果を固定表に展開した。
記号の個別判断は製造キットの生成仕様書と固定規則に記録する。
[Unicode License V3](https://github.com/unicode-org/cldr/blob/release-48/LICENSE)（Unicode-3.0）の著作権・許諾表示を[下記](#unicode-license)に全文収録する。
CLDR本体やICU実行環境を利用者へ要求するものではない。

## 注意

原典およびUnicodeの条件はそれぞれの対象に適用され、SDK本体のライセンスで置き換えられない。
本NOTICEは原典の利用条件を置き換えず、新たな許諾や提供元の保証・推奨を示すものではない。

<a id="upstream-notice"></a>

## 対応元の地図パッケージのNOTICE（原文）

以下は対応元の地図パッケージの文書である。成果物一覧や同梱ファイルの記述は、この言語パックではなく、その地図パッケージを指す。

> # de-2026-gdz-bkg-bund-de-vg250-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | BKG Verwaltungsgebiete 1:250 000 VG250（2026-01-01） |
> | リリースパッケージID | `de-2026-gdz-bkg-bund-de-vg250-adm` |
> | リリース版・基準時点 | VG250、Stand 01.01.2026、UTM32s / Shape / Ebenen版。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### BKG Verwaltungsgebiete 1:250 000 VG250
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。文書については、その中の原典由来の情報に適用する。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `germany_vg250_2026-grid-512-100.wgsmapset.glc`, `germany_vg250_2026-grid-1024-1000.wgsmapset.glc`, `germany_vg250_2026-grid-8192-10000.wgsmapset.glc`, `germany_vg250_2026.giswordbook`, `germany_vg250_2026.utf16.giswordbook`, `germany_vg250_2026.names.csv` |
> | 入力データまたは上流成果物 | Verwaltungsgebiete 1:250 000, Stand 01.01.（VG250 01.01.）。行政区域の面レイヤと行政階層の対応表。 |
> | 入力バージョン・基準時点 | Stand 01.01.2026。原典ZIP名は`vg250_01-01.utm32s.shape.ebenen.zip`。 |
> | 提供者・権利者 | Bundesamt für Kartographie und Geodäsie（BKG）。行政キー等の上流提供者は、下記の原典指定のDatenquellen一覧による。 |
> | 取得日 | 正確な取得日は未記録。最終データ取得年は2026。 |
> | 取得元 | 公式カタログ：[https://gdz.bkg.bund<wbr>.de/index.php/defaul<wbr>t/open-data/verwaltu<wbr>ngsgebiete-1-250-000<wbr>-stand-01-01-vg250-0<wbr>1-01.html](https://gdz.bkg.bund.de/index.php/default/open-data/verwaltungsgebiete-1-250-000-stand-01-01-vg250-01-01.html)。直接配布先：[https://daten.gdz.bk<wbr>g.bund.de/produkte/v<wbr>g/vg250_ebenen_0101/<wbr>aktuell/vg250_01-01.<wbr>utm32s.shape.ebenen.<wbr>zip](https://daten.gdz.bkg.bund.de/produkte/vg/vg250_ebenen_0101/aktuell/vg250_01-01.utm32s.shape.ebenen.zip)。 |
> | ライセンス・利用条件 | Datenlizenz Deutschland – Namensnennung – Version 2.0（`dl-de/by-2-0`）。ライセンス本文：[https://www.govdata.<wbr>de/dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0)。VG250固有の利用条件・出典表示：[https://sgx.geodaten<wbr>zentrum.de/web_publi<wbr>c/gdz/lizenz/deu/nut<wbr>zungsbedingungen_vg2<wbr>50.pdf](https://sgx.geodatenzentrum.de/web_public/gdz/lizenz/deu/nutzungsbedingungen_vg250.pdf)。 |
> | 再配布条件 | 商用・非商用の利用、複製、加工、結合および第三者への提供が認められる。原典が定める提供者名、ライセンス表示と本文への参照、データセットへの参照および加工表示を維持する。公開・外部利用ではBKG指定の出典表示とDatenquellenへの参照を明瞭に表示する。 |
>
> 直接配布先の`aktuell/`は内容が更新されるため、URLだけでは2026年版を固定しない。使用するローカル原典の基準日は同梱の`aktualitaet.txt`で2026-01-01と確認した。正確な取得日・取得経路は未記録である。
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > © [BKG](https://www.bkg.bund.de) 2026 [dl-de/by-2-0](https://www.govdata.de/dl-de/by-2-0), Datenquellen: [https://sgx.geodaten<wbr>zentrum.de/web_publi<wbr>c/gdz/datenquellen/d<wbr>atenquellen_vg_nuts.<wbr>pdf](https://sgx.geodatenzentrum.de/web_public/gdz/datenquellen/datenquellen_vg_nuts.pdf)
> >
> > Derived and processed by Galuchat. Not endorsed by BKG.
>
> BKG指定の出典表示に含まれる年は「最終データ取得年」であり、基準年度を機械的に当てはめる欄ではない。本素材は2026年に作成された原典ZIPを2026年中に確認したため、取得年を2026としている。後年に原典を再取得する場合は取得年を確認して表示を更新する。
>
> Web表示では、上記の`BKG`をBKG公式サイトへ、`dl-de/by-2-0`をライセンス本文へリンクする。Datenquellenの参照先は提供元指定のURLであり、これも維持する。出典表示は提供元指定の形式、英語の加工・非推奨表示は本リリースの表示である。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認したライセンスおよびVG250の利用条件には、ライセンス全文や製品説明書のファイル同梱義務はない。必須の出典・ライセンス・Datenquellenへの参照と加工表示を本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 原典の水面側区域を除外し、陸側区域を採用した。
> * 原典の行政階層の名称と最下位区域の種別を辞書へ対応付け、同名の自治体と自治体非所属区域を区別した。
> * 座標をWGS 84経緯度へ変換し、区域図、名称辞書および原典コードとの対応表へ変換した。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> BKGによる本加工物の公認・保証を意味しない。Galuchatは正確性、完全性、最新性または特定目的への適合性を保証しない。

<a id="unicode-license"></a>

## Unicodeの著作権・許諾表示（全文）

```text
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 2004-2025 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.
Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.
THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.
IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.
Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.

SPDX-License-Identifier: Unicode-3.0
```
