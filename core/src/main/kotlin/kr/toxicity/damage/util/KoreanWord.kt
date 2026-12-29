package kr.toxicity.damage.util

import com.mojang.brigadier.LiteralMessage
import com.mojang.brigadier.StringReader
import com.mojang.brigadier.arguments.ArgumentType
import com.mojang.brigadier.arguments.StringArgumentType
import com.mojang.brigadier.exceptions.SimpleCommandExceptionType
import io.papermc.paper.command.brigadier.argument.CustomArgumentType

/** 공백 전까지 한 단어. 바닐라 word() 는 영문·숫자만 읽어 한글 별명·스킨 이름에서 멈춘다. */
object KoreanWord : CustomArgumentType<String, String> {
    override fun getNativeType(): ArgumentType<String> = StringArgumentType.word()

    override fun parse(reader: StringReader): String {
        val start = reader.cursor
        while (reader.canRead() && !reader.peek().isWhitespace()) reader.skip()
        if (start == reader.cursor) throw SimpleCommandExceptionType(LiteralMessage("값을 입력하십시오.")).createWithContext(reader)
        return reader.string.substring(start, reader.cursor)
    }
}
