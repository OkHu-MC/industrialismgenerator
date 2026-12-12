package okuhuku.industrialismgenerator.content;

import mekanism.api.math.FloatingLong;
import okuhuku.industrialismgenerator.Config;

public enum SolarVariant {
    COMPACT("compact_solar_generator", Kind.NORMAL, 1),
    ARTIFICIAL_X1("artificial_solar_generator", Kind.ARTIFICIAL, 1),
    ARTIFICIAL_X8("artificial_solar_generator_x8", Kind.ARTIFICIAL, 8),
    ARTIFICIAL_X64("artificial_solar_generator_x64", Kind.ARTIFICIAL, 64),
    ARTIFICIAL_X512("artificial_solar_generator_x512", Kind.ARTIFICIAL, 512),
    PERMANENT_X2("permanent_solar_generator_x2", Kind.PERMANENT, 2),
    PERMANENT_X8("permanent_solar_generator_x8", Kind.PERMANENT, 8),
    PERMANENT_X32("permanent_solar_generator_x32", Kind.PERMANENT, 32),
    PERMANENT_X128("permanent_solar_generator_x128", Kind.PERMANENT, 128),
    PERMANENT_X512("permanent_solar_generator_x512", Kind.PERMANENT, 512),
    PERMANENT_X2048("permanent_solar_generator_x2048", Kind.PERMANENT, 2048),
    PERMANENT_X8192("permanent_solar_generator_x8192", Kind.PERMANENT, 8192),
    PERMANENT_X32768("permanent_solar_generator_x32768", Kind.PERMANENT, 32768),
    PERMANENT_X131072("permanent_solar_generator_x131072", Kind.PERMANENT, 131072),
    PERMANENT_X532480("permanent_solar_generator_x532480", Kind.PERMANENT, 532480);

    public enum Kind { NORMAL, ARTIFICIAL, PERMANENT }

    private final String id;
    private final Kind kind;
    private final long multiplier;

    SolarVariant(String id, Kind kind, long multiplier) {
        this.id = id;
        this.kind = kind;
        this.multiplier = multiplier;
    }

    public String id() { return id; }
    public Kind kind() { return kind; }
    public long multiplier() { return multiplier; }

    /** 最大出力(J/t)。1FE = 2.5J の標準比で換算 */
    public FloatingLong maxOutputJoules() {
        return FloatingLong.create(Config.baseFePerTick()).multiply(2.5).multiply(multiplier);
    }
}