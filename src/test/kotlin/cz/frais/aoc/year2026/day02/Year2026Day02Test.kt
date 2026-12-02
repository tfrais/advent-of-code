package cz.frais.aoc.year2026.day02

import cz.frais.aoc.year2026.day02.Year2026Day02.computePart1
import cz.frais.aoc.year2026.day02.Year2026Day02.computePart2
import org.assertj.core.api.Assertions.assertThat
import org.junit.jupiter.api.Test

class Year2026Day02Test {

    @Test
    fun testComputePart1() {
        assertThat(computePart1("obbvb")).isEqualTo(16)
        assertThat(computePart1("roygbv")).isEqualTo(11)
        assertThat(computePart1("vbgyor")).isEqualTo(30)
        assertThat(computePart1("vvvvvv")).isEqualTo(35)
    }

    @Test
    fun testComputePart2() {
        assertThat(computePart2("rybryb")).isEqualTo(32)
        assertThat(computePart2("vrvbvg")).isEqualTo(33)
        assertThat(computePart2("groovyyoyo")).isEqualTo(55)
        assertThat(computePart2("roygbvroygbvroygbv")).isEqualTo(103)
    }

}
