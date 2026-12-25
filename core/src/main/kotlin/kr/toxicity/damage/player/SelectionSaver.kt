package kr.toxicity.damage.player

/** 마지막으로 저장한 것과 장착이 다를 때만 [write]한다. 한 번에 하나씩, 실패하면 다음 저장 때 다시 쓴다. */
internal class SelectionSaver(
    private val data: DamagePlayerDataImpl,
    private val write: (DamagePlayerDataImpl) -> Unit
) {
    private var lastSaved = data.savedSkin()?.name()

    @Synchronized
    fun save() {
        val snapshot = data.snapshot()
        val selected = snapshot.savedSkin()?.name()
        if (selected == lastSaved) return
        write(snapshot)
        lastSaved = selected
    }
}
