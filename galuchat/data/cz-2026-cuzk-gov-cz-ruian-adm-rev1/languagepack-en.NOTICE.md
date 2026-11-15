# cz-2026-cuzk-gov-cz-ruian-adm-languagepack-en NOTICE

本パッケージは、`cz-2026-cuzk-gov-cz-ruian-adm-rev1.zip`内の`czechia_ruian_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### ČÚZK RÚIAN国別SHP

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | RUIAN stát - SHP: Česká republika [1]。採用するレイヤーはOBCE_P、VUSC_P、OKRESY_P。 |
| 入力バージョン・基準時点 | RÚIAN国別SHP、保存済みAtomの更新時刻2026-09-27T20:32:18+02:00に対応する原典。これは2026-01-01基準の行政界ではない。 |
| 提供者・権利者 | Český úřad zeměměřický a katastrální（ČÚZK）。 |
| 取得日 | 未記録。 |
| 取得元 | [https://services.cuzk.gov.cz/](https://services.cuzk.gov.cz/), [https://atom.cuzk.gov.cz/RUIAN-STATY-SHP/datasetFeeds/CZ-00025712-CUZK_RUIAN-STATY-SHP_1.xml](https://atom.cuzk.gov.cz/RUIAN-STATY-SHP/datasetFeeds/CZ-00025712-CUZK_RUIAN-STATY-SHP_1.xml), [https://services.cuzk.gov.cz/shp/stat/epsg-5514/1.zip](https://services.cuzk.gov.cz/shp/stat/epsg-5514/1.zip) |
| ライセンス・利用条件 | Creative Commons Attribution 4.0 International（CC BY 4.0）：[https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)。提供条件：[https://www.cuzk.gov.cz/Uvod/Produkty-a-sluzby/Otevrena-data/Otevrena-data-zakladni-informace.aspx](https://www.cuzk.gov.cz/Uvod/Produkty-a-sluzby/Otevrena-data/Otevrena-data-zakladni-informace.aspx)。 |
| 再配布条件 | 商用利用を含む複製・加工・再配布が可能。提供者への帰属、原典・ライセンスへの参照、提供された権利・免責表示および変更表示を維持する。原典に対する許諾を制限する追加条件・技術的制限を課さず、公式性・公認・推薦を示唆しない。 |

> Source: Český úřad zeměměřický a katastrální (ČÚZK), RÚIAN, source update 2026-09-27. CC BY 4.0.
>
> Adapted by Galuchat. This is not an official or endorsed product of the original provider.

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

> # cz-2026-cuzk-gov-cz-ruian-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | チェコRÚIAN自治体区域（2026年） |
> | リリースパッケージID | `cz-2026-cuzk-gov-cz-ruian-adm` |
> | リリース版・基準時点 | RÚIAN国別SHP、保存済みAtomの更新時刻2026-09-27T20:32:18+02:00に対応する原典。これは2026-01-01基準の行政界ではない。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### ČÚZK RÚIAN国別SHP
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `czechia_ruian_2026-grid-512-100.wgsmapset.glc`, `czechia_ruian_2026-grid-4096-1000.wgsmapset.glc`, `czechia_ruian_2026-grid-8192-10000.wgsmapset.glc`, `czechia_ruian_2026.giswordbook`, `czechia_ruian_2026.utf16.giswordbook`, `czechia_ruian_2026.names.csv` |
> | 入力データまたは上流成果物 | RUIAN stát - SHP: Česká republika [1]。採用するレイヤーはOBCE_P、VUSC_P、OKRESY_P。 |
> | 入力バージョン・基準時点 | RÚIAN国別SHP、保存済みAtomの更新時刻2026-09-27T20:32:18+02:00に対応する原典。これは2026-01-01基準の行政界ではない。 |
> | 提供者・権利者 | Český úřad zeměměřický a katastrální（ČÚZK）。 |
> | 取得日 | 未記録。 |
> | 取得元 | [https://services.cuz<wbr>k.gov.cz/](https://services.cuzk.gov.cz/), [https://atom.cuzk.go<wbr>v.cz/RUIAN-STATY-SHP<wbr>/datasetFeeds/CZ-000<wbr>25712-CUZK_RUIAN-STA<wbr>TY-SHP_1.xml](https://atom.cuzk.gov.cz/RUIAN-STATY-SHP/datasetFeeds/CZ-00025712-CUZK_RUIAN-STATY-SHP_1.xml), [https://services.cuz<wbr>k.gov.cz/shp/stat/ep<wbr>sg-5514/1.zip](https://services.cuzk.gov.cz/shp/stat/epsg-5514/1.zip) |
> | ライセンス・利用条件 | Creative Commons Attribution 4.0 International（CC BY 4.0）：[https://creativecomm<wbr>ons.org/licenses/by/<wbr>4.0/](https://creativecommons.org/licenses/by/4.0/)。提供条件：[https://www.cuzk.gov<wbr>.cz/Uvod/Produkty-a-<wbr>sluzby/Otevrena-data<wbr>/Otevrena-data-zakla<wbr>dni-informace.aspx](https://www.cuzk.gov.cz/Uvod/Produkty-a-sluzby/Otevrena-data/Otevrena-data-zakladni-informace.aspx)。 |
> | 再配布条件 | 商用利用を含む複製・加工・再配布が可能。提供者への帰属、原典・ライセンスへの参照、提供された権利・免責表示および変更表示を維持する。原典に対する許諾を制限する追加条件・技術的制限を課さず、公式性・公認・推薦を示唆しない。 |
>
> 保存済みAtomのrightsには条件なしとの記述があるが、本リリースでは現行の公式提供条件に従いCC BY 4.0を適用条件として案内する。条件なしの表記から、帰属表示が不要であるとは扱わない。
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示と本NOTICEに記載した原典・ライセンス参照を維持すること。
>
> > Source: Český úřad zeměměřický a katastrální (ČÚZK), RÚIAN, source update 2026-09-27. CC BY 4.0.
> >
> > Adapted by Galuchat. This is not an official or endorsed product of the original provider.
>
> CC BY 4.0は帰属表示と変更表示を求める。確認した提供条件では、この製品専用の固定文言は指定されていない。上記は本リリースの帰属・加工表示である。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件に原典ファイル・ライセンス全文の同梱指定はない。出典・ライセンス参照と必要な帰属・加工表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 自治体相当の原典面を採用し、原典コードで広域自治体・郡の名称を結合する。軍事区域を保持し、同名別コードを区別する。
> * CP1250の原典名称をUTF-8・UTF-16LEへ転記し、投影座標からWGS 84経緯度に変換して、区域図・名称辞書・コード対応表へ変換する。
> * 別資料による水域・国境の補正は行わない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。原典ライセンス・提供条件の免責を維持し、利用者の責任で利用すること。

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
