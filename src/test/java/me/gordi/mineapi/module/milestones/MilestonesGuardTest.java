package me.gordi.mineapi.module.milestones;

import com.google.gson.JsonObject;
import org.junit.jupiter.api.Test;

import java.util.HashMap;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** El hito persistido no debe volver a premiarse cuando la caché en memoria está vacía o fría. */
class MilestonesGuardTest {

    @Test
    void readAchievedLoadsPersistedThresholds() {
        JsonObject json = new JsonObject();
        JsonObject ms = new JsonObject();
        ms.addProperty("kills", 100);
        ms.addProperty("hours_played", 50);
        json.add("milestones", ms);

        Map<String, Integer> done = MilestonesModule.readAchieved(json);
        assertEquals(100, done.get("kills"));
        assertEquals(50, done.get("hours_played"));
        assertTrue(MilestonesModule.alreadyGot(done, "kills", 100));
        assertTrue(MilestonesModule.alreadyGot(done, "kills", 50));
        assertFalse(MilestonesModule.alreadyGot(done, "kills", 150));
    }

    @Test
    void emptyCacheWithoutHydrationWouldReAward_butHydratedBlocks() {
        // Simula la caché vacía tras onQuit (el bug) frente a datos en disco.
        Map<String, Integer> empty = new HashMap<>();
        assertFalse(MilestonesModule.alreadyGot(empty, "kills", 100), "mapa vacío = se volvería a premiar");

        JsonObject json = new JsonObject();
        JsonObject ms = new JsonObject();
        ms.addProperty("kills", 100);
        json.add("milestones", ms);
        Map<String, Integer> hydrated = MilestonesModule.readAchieved(json);
        assertTrue(MilestonesModule.alreadyGot(hydrated, "kills", 100), "tras hidratar no se vuelve a premiar");
    }

    @Test
    void missingMilestonesObjectIsSafe() {
        assertTrue(MilestonesModule.readAchieved(null).isEmpty());
        assertTrue(MilestonesModule.readAchieved(new JsonObject()).isEmpty());
    }
}
