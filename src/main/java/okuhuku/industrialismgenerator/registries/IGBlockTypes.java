package okuhuku.industrialismgenerator.registries;

import java.util.EnumMap;
import java.util.EnumSet;
import java.util.Map;
import mekanism.api.Upgrade;
import mekanism.common.block.attribute.Attributes;
import mekanism.generators.common.GeneratorsLang;
import mekanism.generators.common.config.MekanismGeneratorsConfig;
import mekanism.generators.common.content.blocktype.Generator;
import mekanism.generators.common.content.blocktype.Generator.GeneratorBuilder;
import mekanism.generators.common.registries.GeneratorsContainerTypes;
import mekanism.generators.common.registries.GeneratorsSounds;
import okuhuku.industrialismgenerator.content.SolarVariant;
import okuhuku.industrialismgenerator.tile.TileEntityIndustrialSolarGenerator;

public class IGBlockTypes {

    private IGBlockTypes() {
    }

    public static final Map<SolarVariant, Generator<TileEntityIndustrialSolarGenerator>> SOLAR = new EnumMap<>(SolarVariant.class);

    static {
        for (SolarVariant v : SolarVariant.values()) {
            SOLAR.put(v, GeneratorBuilder
                    .createGenerator(() -> IGTileEntityTypes.SOLAR.get(v), GeneratorsLang.DESCRIPTION_SOLAR_GENERATOR)
                    .withGui(() -> GeneratorsContainerTypes.SOLAR_GENERATOR)
                    .withEnergyConfig(() -> MekanismGeneratorsConfig.storageConfig.solarGenerator.get().multiply(v.multiplier()))
                    .withSound(GeneratorsSounds.SOLAR_GENERATOR)
                    .withSupportedUpgrades(EnumSet.of(Upgrade.MUFFLING))
                    .withComputerSupport("industrialismSolarGenerator")
                    .replace(Attributes.ACTIVE)
                    .build());
        }
    }
}