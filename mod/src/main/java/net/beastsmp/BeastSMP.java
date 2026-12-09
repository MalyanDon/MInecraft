package net.beastsmp;

import net.beastsmp.entity.ModEntities;
import net.beastsmp.item.ModItems;
import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class BeastSMP implements ModInitializer {
	public static final String MOD_ID = "beastsmp";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	@Override
	public void onInitialize() {
		ModItems.init();
		ModEntities.init();
		LOGGER.info("[Beast SMP] creatures registered");
	}
}
