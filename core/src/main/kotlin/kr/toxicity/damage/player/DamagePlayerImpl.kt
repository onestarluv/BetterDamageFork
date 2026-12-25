package kr.toxicity.damage.player

import kr.toxicity.damage.api.player.DamagePlayer
import kr.toxicity.damage.api.player.DamagePlayerData
import kr.toxicity.damage.util.CONFIG
import kr.toxicity.damage.util.async
import kr.toxicity.damage.util.handle
import kr.toxicity.damage.util.toPlayerData
import org.bukkit.entity.Player

class DamagePlayerImpl(
    private val player: Player,
) : DamagePlayer {

    private val data = player.uniqueId.toPlayerData()
    private val saver = SelectionSaver(data) { it.save(player.uniqueId) }

    fun reload() {
        data.reload()
    }

    private val task = async(
        CONFIG.autoSaveTime(),
        CONFIG.autoSaveTime()
    ) {
        save()
    }

    init {
        // 퇴장 때까지 미루면 다음 서버가 옛 장착을 먼저 읽을 수 있다. 실패하면 자동 저장이 다시 시도한다.
        data.changed = { async { save() } }
    }

    override fun player(): Player = player
    override fun data(): DamagePlayerData = data

    override fun save() {
        runCatching(saver::save).onFailure {
            it.handle("${player.name} (${player.uniqueId})님의 장착 정보를 저장하지 못했습니다.")
        }
    }

    override fun cancel() {
        task.cancel()
    }
}
