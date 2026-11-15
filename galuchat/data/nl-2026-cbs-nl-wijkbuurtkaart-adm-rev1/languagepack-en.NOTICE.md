# nl-2026-cbs-nl-wijkbuurtkaart-adm-languagepack-en NOTICE

本パッケージは、`nl-2026-cbs-nl-wijkbuurtkaart-adm-rev1.zip`内の`netherlands_municipality_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### CBS Wijk- en Buurtkaart 2026 versie 0

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | CBS Wijk- en Buurtkaart 2026 versie 0の`gemeenten`レイヤ。 |
| 入力バージョン・基準時点 | 2026年版、versie 0。原典ZIP名は`WijkBuurtkaart_2026_v0.zip`。 |
| 提供者・権利者 | Centraal Bureau voor de Statistiek（CBS）。自治体境界の原典はKadasterであり、CBSとKadasterの両者を出典表示する。 |
| 取得日 | 未記録。 |
| 取得元 | 公式配布ページ：[https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart-2026](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart-2026)。直接配布先：[https://geodata.cbs.nl/files/Wijkenbuurtkaart/WijkBuurtkaart_2026_v0.zip](https://geodata.cbs.nl/files/Wijkenbuurtkaart/WijkBuurtkaart_2026_v0.zip)。 |
| ライセンス・利用条件 | 配布ページは、CBSとKadasterを出典表示することを条件としてデジタルgeometryの公開を認めている。CBSの一般Copyright方針は、別段の指定がないコンテンツにCC BY 4.0を適用する。CC BY 4.0：[https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)。CBSのCopyright方針：[https://www.cbs.nl/en-gb/about-us/website/copyright](https://www.cbs.nl/en-gb/about-us/website/copyright)。 |
| 再配布条件 | CBSとKadasterの出典表示を維持する。適用されるCC BY 4.0に従い、原典とライセンスへの参照、加工表示を保持し、許諾された再利用を制限する追加条件を課さない。提供元が加工物を公認・推奨していると示さない。 |

> Source: CBS and Kadaster, Wijk- en Buurtkaart 2026 versie 0.
>
> Derived and processed by Galuchat. Not endorsed by CBS or Kadaster.

### CBS Gemeentelijke indeling op 1 januari 2026

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Gemeentelijke indeling op 1 januari 2026。自治体コード・名称と州コード・名称の対応表。 |
| 入力バージョン・基準時点 | 2026-01-01。原典ファイル名は`gemeenten-alfabetisch-2026.xlsx`。 |
| 提供者・権利者 | Centraal Bureau voor de Statistiek（CBS）。 |
| 取得日 | 未記録。 |
| 取得元 | 公式配布ページ：[https://www.cbs.nl/nl-nl/onze-diensten/methoden/classificaties/overig/gemeentelijke-indelingen-per-jaar/indeling-per-jaar/gemeentelijke-indeling-op-1-januari-2026](https://www.cbs.nl/nl-nl/onze-diensten/methoden/classificaties/overig/gemeentelijke-indelingen-per-jaar/indeling-per-jaar/gemeentelijke-indeling-op-1-januari-2026)。直接配布先：[https://www.cbs.nl/-/media/cbs/onze-diensten/methoden/classificaties/overig/gemeenten-alfabetisch-2026.xlsx](https://www.cbs.nl/-/media/cbs/onze-diensten/methoden/classificaties/overig/gemeenten-alfabetisch-2026.xlsx)。 |
| ライセンス・利用条件 | CBSの一般Copyright方針に基づくCreative Commons Attribution 4.0 International（CC BY 4.0）。CC BY 4.0：[https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)。CBSのCopyright方針：[https://www.cbs.nl/en-gb/about-us/website/copyright](https://www.cbs.nl/en-gb/about-us/website/copyright)。 |
| 再配布条件 | CBSを出典表示し、原典・ライセンスへの参照と加工表示を保持する。許諾された再利用を制限する追加条件を課さず、CBSが加工物を公認・推奨していると示さない。 |

> Source: CBS, Gemeentelijke indeling op 1 januari 2026.
>
> Derived and processed by Galuchat. Not endorsed by CBS.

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

> # nl-2026-cbs-nl-wijkbuurtkaart-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | CBS Wijk- en Buurtkaart 2026 Municipality |
> | リリースパッケージID | `nl-2026-cbs-nl-wijkbuurtkaart-adm` |
> | リリース版・基準時点 | Wijk- en Buurtkaart 2026 versie 0。自治体・州対応表は2026-01-01基準。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### CBS Wijk- en Buurtkaart 2026 versie 0
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。文書については、その中の原典由来の情報に適用する。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `netherlands_municipality_2026-grid-512-100.wgsmapset.glc`, `netherlands_municipality_2026-grid-1024-1000.wgsmapset.glc`, `netherlands_municipality_2026-grid-8192-10000.wgsmapset.glc`, `netherlands_municipality_2026.giswordbook`, `netherlands_municipality_2026.utf16.giswordbook`, `netherlands_municipality_2026.names.csv` |
> | 入力データまたは上流成果物 | CBS Wijk- en Buurtkaart 2026 versie 0の`gemeenten`レイヤ。 |
> | 入力バージョン・基準時点 | 2026年版、versie 0。原典ZIP名は`WijkBuurtkaart_2026_v0.zip`。 |
> | 提供者・権利者 | Centraal Bureau voor de Statistiek（CBS）。自治体境界の原典はKadasterであり、CBSとKadasterの両者を出典表示する。 |
> | 取得日 | 未記録。 |
> | 取得元 | 公式配布ページ：[https://www.cbs.nl/n<wbr>l-nl/dossier/nederla<wbr>nd-regionaal/geograf<wbr>ische-data/wijk-en-b<wbr>uurtkaart-2026](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart-2026)。直接配布先：[https://geodata.cbs.<wbr>nl/files/Wijkenbuurt<wbr>kaart/WijkBuurtkaart<wbr>_2026_v0.zip](https://geodata.cbs.nl/files/Wijkenbuurtkaart/WijkBuurtkaart_2026_v0.zip)。 |
> | ライセンス・利用条件 | 配布ページは、CBSとKadasterを出典表示することを条件としてデジタルgeometryの公開を認めている。CBSの一般Copyright方針は、別段の指定がないコンテンツにCC BY 4.0を適用する。CC BY 4.0：[https://creativecomm<wbr>ons.org/licenses/by/<wbr>4.0/](https://creativecommons.org/licenses/by/4.0/)。CBSのCopyright方針：[https://www.cbs.nl/e<wbr>n-gb/about-us/websit<wbr>e/copyright](https://www.cbs.nl/en-gb/about-us/website/copyright)。 |
> | 再配布条件 | CBSとKadasterの出典表示を維持する。適用されるCC BY 4.0に従い、原典とライセンスへの参照、加工表示を保持し、許諾された再利用を制限する追加条件を課さない。提供元が加工物を公認・推奨していると示さない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Source: CBS and Kadaster, Wijk- en Buurtkaart 2026 versie 0.
> >
> > Derived and processed by Galuchat. Not endorsed by CBS or Kadaster.
>
> 原典はCBSとKadasterの両者の出典表示を求めるが、固定の表示文言は指定していない。上記はその条件を満たす本リリースの表示である。原典および適用ライセンスへの参照は、上表のURLとともに保持する。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した利用条件に原典ファイルやライセンス全文のファイル同梱義務はない。出典、原典・ライセンスへの参照および加工表示を本NOTICEに保持する。 |
>
> #### 加工内容
>
> * `gemeenten`レイヤを採用し、外国領として区分された面を除外した。原典の陸地面・水域面は保持した。
> * 座標をWGS 84経緯度へ変換してZ成分を除去し、区域図、名称辞書および原典コードとの対応表へ変換した。
> * 自治体の陸地・水域属性を名称辞書へ対応付けた。
>
> ### CBS Gemeentelijke indeling op 1 januari 2026
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。文書については、その中の原典由来の情報に適用する。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `netherlands_municipality_2026-grid-512-100.wgsmapset.glc`, `netherlands_municipality_2026-grid-1024-1000.wgsmapset.glc`, `netherlands_municipality_2026-grid-8192-10000.wgsmapset.glc`, `netherlands_municipality_2026.giswordbook`, `netherlands_municipality_2026.utf16.giswordbook`, `netherlands_municipality_2026.names.csv` |
> | 入力データまたは上流成果物 | Gemeentelijke indeling op 1 januari 2026。自治体コード・名称と州コード・名称の対応表。 |
> | 入力バージョン・基準時点 | 2026-01-01。原典ファイル名は`gemeenten-alfabetisch-2026.xlsx`。 |
> | 提供者・権利者 | Centraal Bureau voor de Statistiek（CBS）。 |
> | 取得日 | 未記録。 |
> | 取得元 | 公式配布ページ：[https://www.cbs.nl/n<wbr>l-nl/onze-diensten/m<wbr>ethoden/classificati<wbr>es/overig/gemeenteli<wbr>jke-indelingen-per-j<wbr>aar/indeling-per-jaa<wbr>r/gemeentelijke-inde<wbr>ling-op-1-januari-20<wbr>26](https://www.cbs.nl/nl-nl/onze-diensten/methoden/classificaties/overig/gemeentelijke-indelingen-per-jaar/indeling-per-jaar/gemeentelijke-indeling-op-1-januari-2026)。直接配布先：[https://www.cbs.nl/-<wbr>/media/cbs/onze-dien<wbr>sten/methoden/classi<wbr>ficaties/overig/geme<wbr>enten-alfabetisch-20<wbr>26.xlsx](https://www.cbs.nl/-/media/cbs/onze-diensten/methoden/classificaties/overig/gemeenten-alfabetisch-2026.xlsx)。 |
> | ライセンス・利用条件 | CBSの一般Copyright方針に基づくCreative Commons Attribution 4.0 International（CC BY 4.0）。CC BY 4.0：[https://creativecomm<wbr>ons.org/licenses/by/<wbr>4.0/](https://creativecommons.org/licenses/by/4.0/)。CBSのCopyright方針：[https://www.cbs.nl/e<wbr>n-gb/about-us/websit<wbr>e/copyright](https://www.cbs.nl/en-gb/about-us/website/copyright)。 |
> | 再配布条件 | CBSを出典表示し、原典・ライセンスへの参照と加工表示を保持する。許諾された再利用を制限する追加条件を課さず、CBSが加工物を公認・推奨していると示さない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Source: CBS, Gemeentelijke indeling op 1 januari 2026.
> >
> > Derived and processed by Galuchat. Not endorsed by CBS.
>
> CBSの出典表示は必須であるが、固定の表示文言は指定されていない。上記は本リリースの表示である。原典およびライセンスへの参照は、上表のURLとともに保持する。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した利用条件に原典ファイルやライセンス全文のファイル同梱義務はない。出典、原典・ライセンスへの参照および加工表示を本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 自治体コードで地理データに州コード・名称を対応付け、名称辞書および原典コードとの対応表へ反映した。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> CBSまたはKadasterによる本加工物の公認・保証を意味しない。Galuchatは正確性、完全性、最新性または特定目的への適合性を保証しない。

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
