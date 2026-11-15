# hr-2026-dgu-gov-hr-au-adm-languagepack-en NOTICE

本パッケージは、`hr-2026-dgu-gov-hr-au-adm-rev1.zip`内の`croatia_au_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### DGU INSPIRE Administrative Units

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Upravne jedinice INSPIRE（INSPIRE Administrative Units）。DGUのRegistar prostornih jedinicaに由来する行政・集落・統計区域のGML。 |
| 入力バージョン・基準時点 | 2026年の区域版を含むDGU INSPIRE Administrative Units GML。採用原典の応答生成時刻は2026-09-27T04:27:23.155Z。全区域共通の行政界基準日およびデータセット全体の最終変更日は未確認。 |
| 提供者・権利者 | Državna geodetska uprava（DGU、クロアチア国家測地局）。 |
| 取得日 | 未記録。GMLの応答生成時刻を取得日には読み替えない。 |
| 取得元 | [https://dgu.gov.hr/otvoreni-podaci/6596](https://dgu.gov.hr/otvoreni-podaci/6596), [https://geoportal.dgu.hr/services/atom/au/xml](https://geoportal.dgu.hr/services/atom/au/xml)。対象メタデータ：[https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=446](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=446)。 |
| ライセンス・利用条件 | Otvorena dozvola（OD、クロアチアのオープンライセンス）。提供者の条件：[https://dgu.gov.hr/otvoreni-podaci/6596](https://dgu.gov.hr/otvoreni-podaci/6596)。ライセンス参照：[https://data.gov.hr/otvorena-dozvola](https://data.gov.hr/otvorena-dozvola)。法令本文・Prilog I：[https://narodne-novine.nn.hr/clanci/sluzbeni/2017_07_67_1577.html](https://narodne-novine.nn.hr/clanci/sluzbeni/2017_07_67_1577.html)。 |
| 再配布条件 | 商用・非商用の複製、配布、変更、他データとの統合および製品・アプリケーションへの組込みが認められる。提供者、公開原典URI、ODへの参照および加工表示を維持し、提供者が指定した出典表示・最終変更日がある場合はその表示を維持する。DGUによる公式な支持・公認を示唆しない。 |

> Sadrži informacije tijela javne vlasti u skladu s Otvorenom dozvolom
>
> Source: Državna geodetska uprava (DGU), Upravne jedinice INSPIRE. Otvorena dozvola (OD).
>
> Adapted by Galuchat: settlement selection, association of parent names, coordinate transformation, rasterisation and conversion to map, dictionary and code-table formats. This is not an official or endorsed product of DGU.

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

> # hr-2026-dgu-gov-hr-au-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | クロアチアDGU集落区域（2026年） |
> | リリースパッケージID | `hr-2026-dgu-gov-hr-au-adm` |
> | リリース版・基準時点 | 2026年の区域版を含むDGU INSPIRE Administrative Units GML。採用原典の応答生成時刻は2026-09-27T04:27:23.155Z。各区域の版開始時点は個別であり、応答時刻や2026-01-01を全区域共通の行政界基準日とは扱わない。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### DGU INSPIRE Administrative Units
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `croatia_au_2026-grid-512-100.wgsmapset.glc`, `croatia_au_2026-grid-4096-1000.wgsmapset.glc`, `croatia_au_2026-grid-8192-10000.wgsmapset.glc`, `croatia_au_2026.giswordbook`, `croatia_au_2026.utf16.giswordbook`, `croatia_au_2026.names.csv` |
> | 入力データまたは上流成果物 | Upravne jedinice INSPIRE（INSPIRE Administrative Units）。DGUのRegistar prostornih jedinicaに由来する行政・集落・統計区域のGML。 |
> | 入力バージョン・基準時点 | 2026年の区域版を含むDGU INSPIRE Administrative Units GML。採用原典の応答生成時刻は2026-09-27T04:27:23.155Z。全区域共通の行政界基準日およびデータセット全体の最終変更日は未確認。 |
> | 提供者・権利者 | Državna geodetska uprava（DGU、クロアチア国家測地局）。 |
> | 取得日 | 未記録。GMLの応答生成時刻を取得日には読み替えない。 |
> | 取得元 | [https://dgu.gov.hr/<wbr>otvoreni-podaci/6596](https://dgu.gov.hr/otvoreni-podaci/6596), [https://geoportal.dg<wbr>u.hr/services/atom/a<wbr>u/xml](https://geoportal.dgu.hr/services/atom/au/xml)。対象メタデータ：[https://registri.nip<wbr>p.hr/tcpdf/print/izv<wbr>or_javno.php?id=446](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=446)。 |
> | ライセンス・利用条件 | Otvorena dozvola（OD、クロアチアのオープンライセンス）。提供者の条件：[https://dgu.gov.hr/<wbr>otvoreni-podaci/6596](https://dgu.gov.hr/otvoreni-podaci/6596)。ライセンス参照：[https://data.gov.hr/<wbr>otvorena-dozvola](https://data.gov.hr/otvorena-dozvola)。法令本文・Prilog I：[https://narodne-novi<wbr>ne.nn.hr/clanci/sluz<wbr>beni/2017_07_67_1577<wbr>.html](https://narodne-novine.nn.hr/clanci/sluzbeni/2017_07_67_1577.html)。 |
> | 再配布条件 | 商用・非商用の複製、配布、変更、他データとの統合および製品・アプリケーションへの組込みが認められる。提供者、公開原典URI、ODへの参照および加工表示を維持し、提供者が指定した出典表示・最終変更日がある場合はその表示を維持する。DGUによる公式な支持・公認を示唆しない。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Sadrži informacije tijela javne vlasti u skladu s Otvorenom dozvolom
> >
> > Source: Državna geodetska uprava (DGU), Upravne jedinice INSPIRE. Otvorena dozvola (OD).
> >
> > Adapted by Galuchat: settlement selection, association of parent names, coordinate transformation, rasterisation and conversion to map, dictionary and code-table formats. This is not an official or endorsed product of DGU.
>
> 第1段落は、出典表示が指定されていない場合にODが定める表示文言である。第2・第3段落は本リリースの出典・加工表示であり、DGUが本加工物向けに指定した固定文言ではない。上記表示とともに、次の原典・ライセンスへのリンクを維持する。
>
> 原典：[https://geoportal.dg<wbr>u.hr/services/atom/a<wbr>u/xml](https://geoportal.dgu.hr/services/atom/au/xml)。ライセンス：[https://data.gov.hr/<wbr>otvorena-dozvola](https://data.gov.hr/otvorena-dozvola)。
>
> 採用原典の応答生成時刻は2026-09-27T04:27:23.155Zであるが、データセット全体の最終変更日を意味しない。原典にある個別区域のbeginLifespanVersionも、全体の最終変更日としては表示しない。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件に原典GML・ライセンス全文の同梱指定はない。出典・ライセンス参照と必要な帰属・加工表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 原典の集落区域を採用し、原典の上位区域への参照関係に基づいて県相当区域と市・自治体の名称を関連付ける。国の共通ノード、統計区・国勢調査区は収録しない。
> * 投影座標からWGS 84経緯度へ変換し、区域図・名称辞書・コード対応表へ変換する。原典のクロアチア語名称を保持し、辞書はUTF-8・UTF-16LEへ転記する。
> * 別資料による水域・国境の補正は行わない。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> Galuchatによる加工物の正確性、完全性、最新性、特定目的への適合性は保証しない。原典がDGUの公開データであることは、本加工物がDGUの公式・公認成果物であることを意味しない。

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
