package okuhuku.industrialismgenerator.tile;

import mekanism.api.RelativeSide;
import mekanism.api.math.FloatingLong;
import mekanism.api.providers.IBlockProvider;
import mekanism.generators.common.tile.TileEntitySolarGenerator;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import okuhuku.industrialismgenerator.content.SolarVariant;

public class TileEntityIndustrialSolarGenerator extends TileEntitySolarGenerator {

    private final SolarVariant variant;

    public TileEntityIndustrialSolarGenerator(IBlockProvider block, BlockPos pos, BlockState state, SolarVariant variant) {
        super(block, pos, state, variant::maxOutputJoules);
        this.variant = variant;
    }

    @Override
    protected FloatingLong getConfiguredMax() {
        return variant == null ? FloatingLong.ZERO : variant.maxOutputJoules();
    }

    @Override
    protected RelativeSide[] getEnergySides() {
        return RelativeSide.values();
    }

    @Override
    protected void recheckSettings() {
        if (level == null) {
            return;
        }
        solarCheck = new IGSolarCheck(level, worldPosition);
        if (variant.kind() == SolarVariant.Kind.NORMAL) {
            updateMaxOutputRaw(getConfiguredMax().multiply(solarCheck.getPeakMultiplier()));
        } else {
            updateMaxOutputRaw(getConfiguredMax());
        }
    }

    @Override
    protected boolean checkCanSeeSun() {
        return switch (variant.kind()) {
            case NORMAL -> super.checkCanSeeSun();
            case ARTIFICIAL -> level != null && level.canSeeSky(worldPosition.above());
            case PERMANENT -> true;
        };
    }

    @Override
    public FloatingLong getProduction() {
        if (level == null) {
            return FloatingLong.ZERO;
        }
        return switch (variant.kind()) {
            case NORMAL -> super.getProduction();
            case ARTIFICIAL -> getConfiguredMax().multiply(level.isDay() ? 1.0 : 0.5);
            case PERMANENT -> getConfiguredMax();
        };
    }

    protected static class IGSolarCheck extends SolarCheck {

        public IGSolarCheck(Level world, BlockPos pos) {
            super(world, pos);
        }

        @Override
        public void recheckCanSeeSun() {
            canSeeSun = world.isDay() && world.canSeeSky(pos.above());
        }
    }
}