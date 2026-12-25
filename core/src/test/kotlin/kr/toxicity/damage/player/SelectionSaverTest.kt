package kr.toxicity.damage.player

import kr.toxicity.damage.api.skin.DamageSkin
import java.lang.reflect.Proxy
import java.util.UUID
import kotlin.concurrent.thread
import kotlin.test.*

class SelectionSaverTest {
    private fun skin(name: String) = Proxy.newProxyInstance(
        DamageSkin::class.java.classLoader, arrayOf(DamageSkin::class.java)
    ) { _, method, _ -> if (method.name == "name") name else null } as DamageSkin

    private val data = DamagePlayerDataImpl(UUID.randomUUID(), null, { it.name() != "locked" }, { emptyList() })
    private val written = mutableListOf<String?>()

    @Test
    fun `equipping and clearing are saved at once`() {
        val saver = SelectionSaver(data) { written += it.savedSkin()?.name() }
        data.changed = saver::save
        data.select(skin("a"))
        data.select(skin("a"))
        assertFalse(data.select(skin("locked")))
        data.clearSelection()
        assertEquals(listOf("a", null), written)
    }

    @Test
    fun `failed save is written again next time`() {
        var down = true
        val saver = SelectionSaver(data) { if (down) error("database down") else written += it.savedSkin()?.name() }
        data.select(skin("a"))
        assertFails { saver.save() }
        down = false
        saver.save()
        saver.save()
        assertEquals(listOf<String?>("a"), written)
    }

    @Test
    fun `selection can be read and changed while a save waits for the database`() {
        lateinit var reader: Thread
        val saver = SelectionSaver(data) {
            if (written.isEmpty()) {
                reader = thread { data.select(skin("b")); data.selectedSkin() }
                reader.join(5000)
                assertFalse(reader.isAlive, "blocked by the save")
            }
            written += it.savedSkin()?.name()
        }
        data.select(skin("a"))
        saver.save()
        saver.save()
        assertEquals(listOf<String?>("a", "b"), written)
    }
}
