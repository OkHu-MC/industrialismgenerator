package okuhuku.industrialismgenerator.registries;

import java.util.EnumMap;
import java.util.Map;
import mekanism.common.block.prefab.BlockTile.BlockTileModel;
import mekanism.common.item.block.machine.ItemBlockMachine;
import mekanism.common.registration.impl.BlockDeferredRegister;
import mekanism.common.registration.impl.BlockRegistryObject;
import mekanism.generators.common.content.blocktype.Generator;
import net.minecraft.world.level.material.MapColor;
import okuhuku.industrialismgenerator.Industrialismgenerator;
import okuhuku.industrialismgenerator.content.SolarVariant;
import okuhuku.industrialismgenerator.tile.TileEntityIndustrialSolarGenerator;

public class IGBlocks {

    private IGBlocks() {
    }

    public static final BlockDeferredRegister BLOCKS = new BlockDeferredRegister(Industrialismgenerator.MODID);

    public static final Map<SolarVariant, BlockRegistryObject<BlockTileModel<TileEntityIndustrialSolarGenerator, Generator<TileEntityIndustrialSolarGenerator>>, ItemBlockMachine>> SOLAR = new EnumMap<>(SolarVariant.class);

    static {
        for (SolarVariant v : SolarVariant.values()) {
            SOLAR.put(v, registerSolar(v));
        }
    }

    private static BlockRegistryObject<BlockTileModel<TileEntityIndustrialSolarGenerator, Generator<TileEntityIndustrialSolarGenerator>>, ItemBlockMachine> registerSolar(SolarVariant v) {
        return BLOCKS.register(v.id(),
                () -> new BlockTileModel<>(IGBlockTypes.SOLAR.get(v), properties -> properties.mapColor(MapColor.COLOR_BLUE)),
                ItemBlockMachine::new);
    }
}