package example.invoice;

import example.invoice.InvoiceCalculator.Line;
import example.invoice.InvoiceCalculator.Totals;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

public final class InvoiceAcceptance {
    private static int passed;

    public static void main(String[] args) {
        totals("empty", List.of(), "0", "0", "0");
        totals("group before rounding", List.of(line("5", "10"), line("5.00", "10.00")),
                "10", "1", "11");
        totals("round different rates separately", List.of(line("5", "10"), line("5", "12")),
                "10", "2", "12");
        totals("below half in one band", List.of(line("5", "10"), line("6", "8")),
                "11", "1", "12");
        totals("three decimal places in tax rate", List.of(line("100", "1.005")),
                "100", "1", "101");
        totals("fractional percent below half", List.of(line("3", "12.5")), "3", "0", "3");
        totals("fractional percent at half", List.of(line("4", "12.5")), "4", "1", "5");
        totals("negative tie", List.of(line("-5", "10")), "-5", "-1", "-6");
        totals("refund offsets sale in its band", List.of(line("15", "10"), line("-12", "10.000")),
                "3", "0", "3");
        totals("rates at both limits", List.of(line("14", "0"), line("-5", "100")),
                "9", "-5", "4");
        totals("precision beyond long", List.of(line("100000000000000000005", "10")),
                "100000000000000000005", "10000000000000000001", "110000000000000000006");
        totals("fine decimal below half", List.of(line("1", "49.999999999999999999999999")),
                "1", "0", "1");

        var original = List.of(line("17", "8"), line("-9", "10"), line("8", "8.00"));
        var mutable = new ArrayList<>(original);
        totals("mixed sale and refund", mutable, "16", "1", "17");
        check("preserve input", mutable.equals(original));
        Collections.reverse(mutable);
        totals("permutation", mutable, "16", "1", "17");

        reject("null invoice", NullPointerException.class, () -> InvoiceCalculator.calculate(null));
        reject("null line", NullPointerException.class,
                () -> InvoiceCalculator.calculate(Arrays.asList(line("1", "0"), null)));
        reject("null net", NullPointerException.class,
                () -> InvoiceCalculator.calculate(List.of(new Line(null, BigDecimal.ONE))));
        reject("null rate", NullPointerException.class,
                () -> InvoiceCalculator.calculate(List.of(new Line(BigDecimal.ONE, null))));
        reject("fraction of a yen", IllegalArgumentException.class,
                () -> InvoiceCalculator.calculate(List.of(line("-0.01", "0"))));
        reject("negative rate", IllegalArgumentException.class,
                () -> InvoiceCalculator.calculate(List.of(line("1", "-0.01"))));
        reject("rate above 100", IllegalArgumentException.class,
                () -> InvoiceCalculator.calculate(List.of(line("1", "100.01"))));
        System.out.println("PASS " + passed + " acceptance checks");
    }

    private static Line line(String net, String rate) {
        return new Line(new BigDecimal(net), new BigDecimal(rate));
    }

    private static void totals(String name, List<Line> lines, String net, String tax, String gross) {
        var expected = new Totals(new BigDecimal(net), new BigDecimal(tax), new BigDecimal(gross));
        var actual = InvoiceCalculator.calculate(lines);
        check(name + " expected=" + expected + " actual=" + actual, expected.equals(actual));
    }

    private static void reject(String name, Class<? extends RuntimeException> type, Runnable operation) {
        try {
            operation.run();
        } catch (RuntimeException failure) {
            check(name + " rejected with " + failure.getClass().getSimpleName(), type.isInstance(failure));
            return;
        }
        throw new AssertionError(name + " accepted");
    }

    private static void check(String name, boolean condition) {
        if (!condition) {
            throw new AssertionError(name);
        }
        passed++;
        System.out.println("PASS " + name);
    }
}
