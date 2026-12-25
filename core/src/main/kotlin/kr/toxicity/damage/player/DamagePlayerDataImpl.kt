package kr.toxicity.damage.player

import kr.toxicity.damage.api.player.DamagePlayerData
import kr.toxicity.damage.api.skin.DamageSkin
import kr.toxicity.damage.manager.DamageSkinManagerImpl
import org.bukkit.Bukkit
import java.util.UUID
import java.util.Collections

class DamagePlayerDataImpl(
    private val uuid: UUID,
    private var selected: DamageSkin?,
    private val owns: (DamageSkin) -> Boolean = { skin ->
        Bukkit.getPlayer(uuid)?.hasPermission("betterdamage.skin.${skin.name()}") == true
    },
    private val available: () -> Collection<DamageSkin> = {
        DamageSkinManagerImpl.allNames().mapNotNull(DamageSkinManagerImpl::skin)
    }
) : DamagePlayerData {
    /** 장착·해제 직후 부른다. */
    @Volatile
    var changed: () -> Unit = {}

    override fun skins(): Collection<DamageSkin> = Collections.unmodifiableList(available().filter(owns))

    @Synchronized
    fun reload() {
        selected = selected?.let { DamageSkinManagerImpl.skin(it.name()) }
    }

    override fun select(skin: DamageSkin): Boolean {
        if (!owns(skin)) return false
        synchronized(this) { selected = skin }
        changed()
        return true
    }

    // Revocation takes effect the next time an effect is used.
    @Synchronized
    override fun selectedSkin(): DamageSkin? = selected?.takeIf(owns)

    override fun clearSelection() {
        synchronized(this) { selected = null }
        changed()
    }

    /** 저장용 사본. DB를 기다리는 동안 원본을 잠그지 않는다. */
    fun snapshot() = DamagePlayerDataImpl(uuid, savedSkin(), owns, available)

    // Saving also works after the player disconnects.
    @Synchronized
    fun savedSkin(): DamageSkin? = selected
}
