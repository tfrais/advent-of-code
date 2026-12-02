package cz.frais.aoc.year2026.day01

import cz.frais.aoc.year2026.day01.Year2026Day01.computePart1
import cz.frais.aoc.year2026.day01.Year2026Day01.computePart2
import org.assertj.core.api.Assertions.assertThat
import org.junit.jupiter.api.Test

class Year2026Day01Test {

    @Test
    fun testComputePart1() {
        val input = object {}.javaClass.getResource("/2026/day01_test_input.txt")!!.readText()
        assertThat(computePart1(input)).isEqualTo(186276)
    }

    @Test
    fun testComputePart2() {
        val input = object {}.javaClass.getResource("/2026/day01_test_input.txt")!!.readText()
        assertThat(computePart2(input)).isEqualTo(193050)
    }

}
