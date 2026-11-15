# ca-2021-statcan-gc-ca-csd-cbf-stat-csd-languagepack-en NOTICE

本パッケージは`ca-2021-statcan-gc-ca-csd-cbf-stat-csd-rev1.zip`内の`statcan-csd-2021.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、Galuchatによる派生加工物である。

## 基準データの出典と利用条件

以下は基準リリースの記録・帰属表示を引き継いだもの。既存の加工表示は上流での加工履歴を表す。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Census Subdivision 2021, Cartographic Boundary File, English Shapefile（`lcsd000b21a_e`） |
| 入力バージョン・基準時点 | 2021年版。地理的基準日は2021-01-01、原典ZIP内XMLに記載された公開年月は2021-11。 |
| 提供者・権利者 | Government of Canada; Statistics Canada |
| 取得日 | 未記録 |
| 取得元 | [2021 Census Boundary Files配布ページ](https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21) |
| ライセンス・利用条件 | 原典ZIP内`lcsd000b21a_e.xml`に示された[Open Government Licence – Canada 2.0](https://open.canada.ca/en/open-government-licence-canada)。 |
| 再配布条件 | 原典の出典を明示し、可能な場合はライセンスへのリンクを付ける。提供者による承認・推奨を示唆してはならない。名称、紋章、ロゴ、商標および第三者の権利はこのライセンスによる許諾対象外である。 |

> Contains information licensed under the Open Government Licence – Canada.
>
> Derived and processed by the Galuchat project. This product is not endorsed by Statistics Canada or the Government of Canada.

## 本言語パックでの追加加工と照合資料

基準辞書のコード順・所属・階層を維持し、明示した採用・補正・転写・ASCII変換を行った。
通常形式GisWordBookと、原文・採用表記・ASCII結果の対照表、固定規則を作成した。
原典の帰属・利用条件、既存の加工履歴およびこの追加加工表示を再配布時も維持すること。

### 名称補正の照合資料

Statistics Canada, Standard Geographical Classification (SGC) 2021。
[CSDUID 6104006の名称](https://www23.statcan.gc.ca/imdb/p3VD.pl?CLV=4&CPV=6104006&CST=01012021&CVD=1341558&Function=getVD&MLV=4&TVD=1346772&wbdisable=true)と[CSDTYPEの公式分類](https://www.statcan.gc.ca/en/subjects/standard/sgc/2021/tablef)を確認に使用した。
この照合資料には[Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence)の表示を保持する。

> Adapted from Statistics Canada, Standard Geographical Classification (SGC) 2021, reference date 2021-01-01. This does not constitute an endorsement by Statistics Canada of this product.

文字化け1件の補正と属性3種類の表示別名をGaluchatの加工として追加した。表示別名はStatistics Canadaが指定する公式略号ではない。

### ASCII変換規則の参考データ

Unicode, Inc., [CLDR 48 Latin-ASCII](https://github.com/unicode-org/cldr/blob/release-48/common/transforms/Latin-ASCII.xml)。
Copyright © 1991-2013 Unicode, Inc. / Copyright © 2004-2025 Unicode, Inc.
本対象で必要な文字対応を固定表として採用した。[Unicode License V3](https://github.com/unicode-org/cldr/blob/release-48/LICENSE)（Unicode-3.0）の著作権・許諾表示を[下記](#unicode-license)に全文収録する。

## 注意

各利用条件はそれぞれの対象に適用され、SDK本体のライセンスで置き換えられない。
本NOTICEは原典の利用条件を置き換えず、新たな許諾や提供者の保証・推奨を示すものではない。
原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。

<a id="upstream-notice"></a>

## 対応元の地図パッケージのNOTICE（原文）

以下は対応元の地図パッケージの文書である。成果物一覧や同梱ファイルの記述は、この言語パックではなく、その地図パッケージを指す。

> # ca-2021-statcan-gc-ca-csd-cbf-stat-csd NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | Statistics Canada 2021 Census Subdivision Cartographic Boundary File |
> | リリースパッケージID | `ca-2021-statcan-gc-ca-csd-cbf-stat-csd` |
> | リリース版・基準時点 | 2021 Census Cartographic Boundary File。地理的基準日は2021-01-01。 |
>
> このリリースパッケージは、Statistics Canadaの2021年Census Subdivision Cartographic Boundary FileをGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### Statistics Canada 2021 Census Subdivision Cartographic Boundary File
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `statcan-csd-2021-wgs84-grid-512-100.wgsmapset.glc`, `statcan-csd-2021-wgs84-grid-4096-1000.wgsmapset.glc`, `statcan-csd-2021-wgs84-grid-16384-10000.wgsmapset.glc`, `statcan-csd-2021.giswordbook`, `statcan-csd-2021.utf16.giswordbook`, `statcan-csd-2021.names.csv`, `data-spec.md` |
> | 入力データまたは上流成果物 | Census Subdivision 2021, Cartographic Boundary File, English Shapefile（`lcsd000b21a_e`） |
> | 入力バージョン・基準時点 | 2021年版。地理的基準日は2021-01-01、原典ZIP内XMLに記載された公開年月は2021-11。 |
> | 提供者・権利者 | Government of Canada; Statistics Canada |
> | 取得日 | 未記録 |
> | 取得元 | [2021 Census Boundary Files配布ページ](https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21) |
> | ライセンス・利用条件 | 原典ZIP内`lcsd000b21a_e.xml`に示された[Open Government Licence – Canada 2.0](https://open.canada.ca/en/open-government-licence-canada)。 |
> | 再配布条件 | 原典の出典を明示し、可能な場合はライセンスへのリンクを付ける。提供者による承認・推奨を示唆してはならない。名称、紋章、ロゴ、商標および第三者の権利はこのライセンスによる許諾対象外である。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Contains information licensed under the Open Government Licence – Canada.
> >
> > Derived and processed by the Galuchat project. This product is not endorsed by Statistics Canada or the Government of Canada.
>
> 原典XMLはライセンスを指定するが、個別の定型帰属文は確認できない。最初の文は、提供者指定の文言がない場合に[ライセンス本文](https://open.canada.ca/en/open-government-licence-canada)が定める帰属文である。2番目の文は本加工物の加工表示であり、原典提供者の文言ではない。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 本リリースは原典Shapefile ZIPを再梱包せず、原典XMLの同梱を求める条件も確認されていない。出典とライセンスへのリンクは本NOTICEに記載する。 |
>
> #### 加工内容
>
> * 原典の境界をEPSG:4326へ再投影した。
> * 原典に含まれる無効geometryを、派生したpreparedデータに限って補正した。原典ZIPは変更していない。
> * `CSDUID`から直接値と辞書の対応を作り、サンプリング・値変換・格納形式変換を経て区域図と名称辞書を作成した。別の海岸線・内水面マスクによる追加クリップは行っていない。
>
> ## 利用条件と注意
>
> 各成果物には、上記の出典表示とライセンス条件が適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典は現状有姿で提供され、Statistics Canadaは正確性、完全性、最新性または特定目的への適合性を保証しない。境界データは法的境界の確定、測量、航海、緊急対応または工学用途に用いるものではない。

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
