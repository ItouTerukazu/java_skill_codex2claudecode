package example.invoice;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.TreeMap;

public final class InvoiceCalculator {
    private static final BigDecimal HUNDRED = BigDecimal.valueOf(100);
    private static final BigDecimal FIFTY = BigDecimal.valueOf(50);

    private InvoiceCalculator() {}

    public record Line(BigDecimal netYen, BigDecimal taxRatePercent) {
        public Line {
            Objects.requireNonNull(netYen, "netYen");
            Objects.requireNonNull(taxRatePercent, "taxRatePercent");
            if (netYen.scale() > 0 && netYen.stripTrailingZeros().scale() > 0) {
                throw new IllegalArgumentException("netYen must be a whole number of yen");
            }
            if (taxRatePercent.signum() < 0 || taxRatePercent.compareTo(HUNDRED) > 0) {
                throw new IllegalArgumentException("taxRatePercent must be between 0 and 100");
            }
            netYen = netYen.setScale(0);
        }
    }

    public record Totals(BigDecimal netYen, BigDecimal taxYen, BigDecimal grossYen) {}

    public static Totals calculate(List<Line> lines) {
        Objects.requireNonNull(lines, "lines");
        // TreeMap groups rates by numeric value, including 10 and 10.00.
        Map<BigDecimal, BigDecimal> netByRate = new TreeMap<>();
        for (Line line : lines) {
            Objects.requireNonNull(line, "line");
            netByRate.merge(line.taxRatePercent(), line.netYen(), BigDecimal::add);
        }

        BigDecimal net = BigDecimal.ZERO;
        BigDecimal tax = BigDecimal.ZERO;
        for (var band : netByRate.entrySet()) {
            BigDecimal bandNet = band.getValue();
            net = net.add(bandNet);
            BigDecimal hundredthsOfYen = bandNet.multiply(band.getKey());
            // A tax below half a yen rounds to zero even for extremely small decimal rates.
            if (hundredthsOfYen.abs().compareTo(FIFTY) >= 0) {
                tax = tax.add(hundredthsOfYen.divide(HUNDRED, 0, RoundingMode.HALF_UP));
            }
        }
        return new Totals(net, tax, net.add(tax));
    }
}
