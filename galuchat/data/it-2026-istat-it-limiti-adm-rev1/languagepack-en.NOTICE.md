# it-2026-istat-it-limiti-adm-languagepack-en NOTICE

本パッケージは、`it-2026-istat-it-limiti-adm-rev1.zip`内の`italy_istat_2026.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### Istituto nazionale di statistica（Istat）行政界

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Confini delle unità amministrative a fini statisticiの`Com01012026_WGS84`、`ProvCM01012026_WGS84`、`Reg01012026_WGS84`。 |
| 入力バージョン・基準時点 | 2026-01-01、非簡略化版。原典ZIP名は`Limiti01012026.zip`。 |
| 提供者・権利者 | Istituto nazionale di statistica（Istat）。 |
| 取得日 | 未記録。 |
| 取得元 | Istat行政界の配布ページ：[https://www.istat.it/notizia/confini-delle-unita-amministrative-a-fini-statistici-al-1-gennaio-2018-2/](https://www.istat.it/notizia/confini-delle-unita-amministrative-a-fini-statistici-al-1-gennaio-2018-2/), 非簡略化版ZIP：[https://www.istat.it/storage/cartografia/confini_amministrativi/non_generalizzati/2026/Limiti01012026.zip](https://www.istat.it/storage/cartografia/confini_amministrativi/non_generalizzati/2026/Limiti01012026.zip)。 |
| ライセンス・利用条件 | Creative Commons Attribution 4.0 International：[https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/), Istat Open Dataの利用案内：[https://www.istat.it/dati/open-data/](https://www.istat.it/dati/open-data/)。 |
| 再配布条件 | Istatを出典表示し、原典・ライセンスへの参照と加工表示を維持する。商用利用を含む再利用が可能。 |

> Source: Istat, Confini delle unità amministrative a fini statistici, 1 January 2026. Licensed under CC BY 4.0.
>
> Derived and processed by Galuchat; not an official Istat product.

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

> # it-2026-istat-it-limiti-adm NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | Istat行政界（2026-01-01、非簡略化版） |
> | リリースパッケージID | `it-2026-istat-it-limiti-adm` |
> | リリース版・基準時点 | Istat 2026-01-01基準、非簡略化版。 |
>
> このリリースパッケージは、以下に記載する原典データをGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### Istituto nazionale di statistica（Istat）行政界
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `italy_istat_2026-grid-512-100.wgsmapset.glc`, `italy_istat_2026-grid-4096-1000.wgsmapset.glc`, `italy_istat_2026-grid-8192-10000.wgsmapset.glc`, `italy_istat_2026.giswordbook`, `italy_istat_2026.utf16.giswordbook`, `italy_istat_2026.names.csv` |
> | 入力データまたは上流成果物 | Confini delle unità amministrative a fini statisticiの`Com01012026_WGS84`、`ProvCM01012026_WGS84`、`Reg01012026_WGS84`。 |
> | 入力バージョン・基準時点 | 2026-01-01、非簡略化版。原典ZIP名は`Limiti01012026.zip`。 |
> | 提供者・権利者 | Istituto nazionale di statistica（Istat）。 |
> | 取得日 | 未記録。 |
> | 取得元 | Istat行政界の配布ページ：[https://www.istat.it/<wbr>notizia/confini-delle-<wbr>unita-amministrative-<wbr>a-fini-statistici-al-<wbr>1-gennaio-2018-2/](https://www.istat.it/notizia/confini-delle-unita-amministrative-a-fini-statistici-al-1-gennaio-2018-2/), 非簡略化版ZIP：[https://www.istat.it/<wbr>storage/cartografia/<wbr>confini_amministrativi/<wbr>non_generalizzati/<wbr>2026/<wbr>Limiti01012026.zip](https://www.istat.it/storage/cartografia/confini_amministrativi/non_generalizzati/2026/Limiti01012026.zip)。 |
> | ライセンス・利用条件 | Creative Commons Attribution 4.0 International：[https://<wbr>creativecommons.org/<wbr>licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/), Istat Open Dataの利用案内：[https://www.istat.it/<wbr>dati/open-data/](https://www.istat.it/dati/open-data/)。 |
> | 再配布条件 | Istatを出典表示し、原典・ライセンスへの参照と加工表示を維持する。商用利用を含む再利用が可能。 |
>
> #### 必須帰属表示・加工表示
>
> 再配布時は、少なくとも次の表示を維持すること。
>
> > Source: Istat, Confini delle unità amministrative a fini statistici, 1 January 2026. Licensed under CC BY 4.0.
> >
> > Derived and processed by Galuchat; not an official Istat product.
>
> Istatは出典表示を求めるが、この製品専用の固定文言は指定していない。上記は本リリースで採用する帰属・加工表示である。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件に、原典ファイルやライセンス全文の同梱指定はない。出典・ライセンス参照および加工表示は本NOTICEに保持する。 |
>
> #### 加工内容
>
> * 原典の非簡略化版Comune面を採用し、県・大都市圏等とRegioneの名称を原典コードで結合した。地理的区分は行政階層に採用していない。
> * 原典のUTF-8名称を保持し、投影座標からWGS 84経緯度へ再投影して、区域図・辞書・原典コード対応表へ変換した。
>
> ## 利用条件と注意
>
> 各成果物には、適用される出典・利用条件グループの条件がすべて適用される。必須帰属表示および加工表示を維持し、原典の利用条件に従うこと。本NOTICEは原典の利用条件を置き換えず、新たな利用許諾を与えるものではない。
>
> 原典および加工物の正確性、完全性、最新性、特定目的への適合性は保証されない。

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
