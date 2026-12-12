package okuhuku.industrialismgenerator.registries;

import java.util.EnumMap;
import java.util.Map;
import mekanism.common.registration.impl.TileEntityTypeDeferredRegister;
import mekanism.common.registration.impl.TileEntityTypeRegistryObject;
import mekanism.common.tile.base.TileEntityMekanism;
import okuhuku.industrialismgenerator.Industrialismgenerator;
import okuhuku.industrialismgenerator.content.SolarVariant;
import okuhuku.industrialismgenerator.tile.TileEntityIndustrialSolarGenerator;

public class IGTileEntityTypes {

    private IGTileEntityTypes() {
    }

    public static final TileEntityTypeDeferredRegister TILE_ENTITY_TYPES = new TileEntityTypeDeferredRegister(Industrialismgenerator.MODID);

    public static final Map<SolarVariant, TileEntityTypeRegistryObject<TileEntityIndustrialSolarGenerator>> SOLAR = new EnumMap<>(SolarVariant.class);

    static {
        for (SolarVariant v : SolarVariant.values()) {
            SOLAR.put(v, TILE_ENTITY_TYPES.register(IGBlocks.SOLAR.get(v),
                    (pos, state) -> new TileEntityIndustrialSolarGenerator(IGBlocks.SOLAR.get(v), pos, state, v),
                    TileEntityMekanism::tickServer, TileEntityMekanism::tickClient));
        }
    }
}