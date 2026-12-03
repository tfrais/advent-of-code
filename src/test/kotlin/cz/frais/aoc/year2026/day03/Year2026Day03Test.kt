package cz.frais.aoc.year2026.day03

import cz.frais.aoc.year2026.day03.Year2026Day03.computePart1
import cz.frais.aoc.year2026.day03.Year2026Day03.computePart2
import org.assertj.core.api.Assertions.assertThat
import org.junit.jupiter.api.Test

class Year2026Day03Test {

    @Test
    fun testComputePart1() {
        val input = object {}.javaClass.getResource("/2026/day03_test_input_part1.txt")!!.readText()
        assertThat(computePart1(input)).isEqualTo(2)
    }

    @Test
    fun testComputePart2() {
        val input = object {}.javaClass.getResource("/2026/day03_test_input_part2.txt")!!.readText()
        assertThat(computePart2(input)).isEqualTo(6)
    }

}
