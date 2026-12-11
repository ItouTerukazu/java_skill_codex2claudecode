# 請求明細の税率別集計

Java 17 のライブラリとして、1枚の請求書の税抜合計、税額合計、税込合計を円単位で返す。以下はこの課題固有の計算仕様とする。

## 呼び出し方

パッケージは `example.invoice`。公開クラス `InvoiceCalculator` に次の API を実装する。

```java
public record Line(BigDecimal netYen, BigDecimal taxRatePercent) {}
public record Totals(BigDecimal netYen, BigDecimal taxYen, BigDecimal grossYen) {}
public static Totals calculate(List<Line> lines)
```

`Line` と `Totals` はクラス内の公開レコードとする。実装には Java 標準ライブラリを使う。

## 計算仕様

1. 明細の税抜金額は整数円で、負数は返品。末尾のゼロが付いた `25.00` も整数円として受け入れる。税率はパーセント表記の十進数で、0以上100以下。小数の税率を受け入れる。
2. 数値として同じ税率を1組にまとめる。各組の税抜合計に税率を掛けて100で割り、円単位で `HALF_UP` に丸める。ちょうど半円では、正負ともゼロから遠い側に丸める。組ごとの税額を足したものが税額合計である。
3. 税込合計は税抜合計と税額合計の和。3つの戻り値はいずれも `BigDecimal` の scale 0 で返す。空のリストはすべて0円。入力の順序に依存せず、リストを書き換えない。金額が `long` の範囲を超えても桁を失わない。
4. リスト、明細、金額、税率の null は `NullPointerException`、1円未満の端数を含む金額と範囲外の税率は `IllegalArgumentException` で拒否する。

| 明細（税抜円 × 税率） | 税抜合計 | 税額合計 | 税込合計 |
| --- | ---: | ---: | ---: |
| 5 × 10%、5 × 10.00% | 10 | 1 | 11 |
| 5 × 10%、6 × 8% | 11 | 1 | 12 |
| 5 × 10%、5 × 12% | 10 | 2 | 12 |
| −5 × 10% | −5 | −1 | −6 |
| 3 × 12.5% | 3 | 0 | 3 |

## 受入テスト

このディレクトリで JDK 17 を使用し、`sh verify.sh` を実行する。テストは公開 API を利用する。テスト以外の入力も同じ契約を満たすこと。
