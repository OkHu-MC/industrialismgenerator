package okuhuku.industrialismgenerator.registries;

import java.util.List;
import net.minecraft.world.item.Item;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import okuhuku.industrialismgenerator.Industrialismgenerator;

public class IGItems {

    private IGItems() {
    }

    public static final DeferredRegister<Item> ITEMS = DeferredRegister.create(ForgeRegistries.ITEMS, Industrialismgenerator.MODID);

    public static final List<String> IDS = List.of(
            "carbon_fiber", "carbon_mesh", "carbon_plate",
            "ferrospeculum_alloy_ingot", "ferrospeculum_alloy_plate",
            "iridium_ingot", "osmiridium_ingot", "osmiridium_alloy");

    static {
        for (String id : IDS) {
            ITEMS.register(id, () -> new Item(new Item.Properties()));
        }
    }
}