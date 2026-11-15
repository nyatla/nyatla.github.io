# cl-2023-ine-gob-cl-apc-stat-distrito-censal-languagepack-en NOTICE

本パッケージは、`cl-2023-ine-gob-cl-apc-stat-distrito-censal-rev1.zip`内の`chile_ine_apc_2023.giswordbook`を基準とするASCII言語パックである。
原典提供者が配布・公認した言語パックではなく、基準の表記からASCII表示へ加工したGaluchatの成果物である。

## 原典と利用条件

以下は、基準リリースの出典・版・利用条件・帰属表示を引き継いだ記録である。
既存の加工表示は上流での加工履歴を示し、本言語パックで追加した加工は次節に記載する。対応元の地図パッケージの出典・利用条件・加工・権利表示は、[下記の原文](#upstream-notice)に保持する。

### INE Actualización Precensal 2023

| 項目 | 基準リリースに記録された内容 |
| --- | --- |
| 入力データまたは上流成果物 | Base cartográfica APC2023、16地域のDistritalおよび所属照合用Comunal。 |
| 入力バージョン・基準時点 | Actualización Precensal 2023（APC2023）。Censo 2024の準備用地図であり、2017年版として扱わない。 |
| 提供者・権利者 | Instituto Nacional de Estadísticas（INE）、Chile。 |
| 取得日 | 2026-10-06（取得済み16ZIPのファイルスタンプ、Asia/Tokyoに基づく）。 |
| 取得元 | [INE Geodatos Abiertos公式配布案内](https://www.ine.gob.cl/herramientas/portal-de-mapas/geodatos-abiertos) |
| ライセンス・利用条件 | [Creative Commons Attribution-ShareAlike 4.0 International（CC BY-SA 4.0）](https://creativecommons.org/licenses/by-sa/4.0/), [提供元の利用条件](https://www.ine.gob.cl/terminos-de-uso-y-licencia-de-datos-abiertos)。 |
| 再配布条件 | INEの利用規約第III部に従い、原典・ライセンスへのリンク、帰属表示、変更表示を維持する。原典を加工した地図・辞書・対応表はCC BY-SA 4.0の継承条件に従って配布する。商用利用を含む加工・再配布が可能であり、ライセンスが認める利用を妨げる追加の法的条件・技術的制限を課さない。 |

> Fuente: Instituto Nacional de Estadísticas (INE), Base cartográfica Actualización Precensal 2023 (APC2023). CC BY-SA 4.0.
>
> Adaptado por Galuchat; las transformaciones son de Galuchat, no del INE.

原典を加工した本Wordbook・名称対照表は、原典と同じCC BY-SA 4.0の条件で配布する。文字対応表の参考データのUnicode-3.0表示も維持する。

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

> # cl-2023-ine-gob-cl-apc-stat-distrito-censal NOTICE
>
> | 項目 | 内容 |
> | --- | --- |
> | データセット名 | チリ国勢調査District（APC2023） |
> | リリースパッケージID | `cl-2023-ine-gob-cl-apc-stat-distrito-censal` |
> | リリース版・基準時点 | Actualización Precensal 2023（APC2023）。Censo 2024の準備用地図であり、2017年版として扱わない。 |
>
> このリリースパッケージは、以下に記載する原典データまたは上流成果物をGaluchat用に加工したものである。原典の提供者または権利者が、この加工物の内容を保証または推奨するものではない。
>
> ## 出典・ライセンス・許諾情報
>
> ### INE Actualización Precensal 2023
>
> このグループは、同一の出典、利用条件および必須表示が適用される成果物をまとめる。
>
> | 項目 | 内容 |
> | --- | --- |
> | 対象成果物 | `data-spec.md`, `NOTICE.md`, `chile_ine_apc_2023-grid-512-100.wgsmapset.glc`, `chile_ine_apc_2023-grid-4096-1000.wgsmapset.glc`, `chile_ine_apc_2023-grid-8192-10000.wgsmapset.glc`, `chile_ine_apc_2023.giswordbook`, `chile_ine_apc_2023.utf16.giswordbook`, `chile_ine_apc_2023.names.csv` |
> | 入力データまたは上流成果物 | Base cartográfica APC2023、16地域のDistritalおよび所属照合用Comunal。 |
> | 入力バージョン・基準時点 | Actualización Precensal 2023（APC2023）。Censo 2024の準備用地図であり、2017年版として扱わない。 |
> | 提供者・権利者 | Instituto Nacional de Estadísticas（INE）、Chile。 |
> | 取得日 | 2026-10-06（取得済み16ZIPのファイルスタンプ、Asia/Tokyoに基づく）。 |
> | 取得元 | [INE Geodatos Abiertos公式配布案内](https://www.ine.gob.cl/herramientas/portal-de-mapas/geodatos-abiertos) |
> | ライセンス・利用条件 | [Creative Commons Attribution-ShareAlike 4.0 International（CC BY-SA 4.0）](https://creativecommons.org/licenses/by-sa/4.0/), [提供元の利用条件](https://www.ine.gob.cl/terminos-de-uso-y-licencia-de-datos-abiertos)。 |
> | 再配布条件 | INEの利用規約第III部に従い、原典・ライセンスへのリンク、帰属表示、変更表示を維持する。原典を加工した地図・辞書・対応表はCC BY-SA 4.0の継承条件に従って配布する。商用利用を含む加工・再配布が可能であり、ライセンスが認める利用を妨げる追加の法的条件・技術的制限を課さない。 |
>
> #### 必須帰属表示・加工表示
>
> 提供元は帰属・変更の表示を求めるが、このデータセット専用の固定文言は指定していない。以下は本リリースで採用する表示である。
>
> > Fuente: Instituto Nacional de Estadísticas (INE), Base cartográfica Actualización Precensal 2023 (APC2023). CC BY-SA 4.0.
> >
> > Adaptado por Galuchat; las transformaciones son de Galuchat, no del INE.
>
> この加工データに適用する継承条件を、SDKプログラム一般のライセンスと同一視しない。個人・法人の再識別を禁じるINEの一般利用条件も適用される。
>
> #### 同梱文書・付属ファイル
>
> | ファイル | 同梱理由 |
> | --- | --- |
> | 該当なし | 確認した条件では原典ZIP、XMLまたはライセンス全文の同梱は指定されていない。本NOTICEに帰属、ライセンスへのリンク、変更および継承条件を保持する。 |
>
> #### 加工内容
>
> - 地域別の国勢調査District面とその所属・分類を採用し、街区、都市範囲、道路、建築物点は収録していない。
> - SIRGAS 2000の座標をWGS 84として扱う変換操作を適用し、原典コード・名称を区域図、名称辞書、対応表へ加工した。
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
