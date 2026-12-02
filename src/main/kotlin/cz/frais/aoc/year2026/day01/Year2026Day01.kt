package cz.frais.aoc.year2026.day01

import cz.frais.aoc.AdventOfCodeDaySolution

object Year2026Day01 : AdventOfCodeDaySolution {

    override fun computePart1(input: String) =
        input.lines().map(String::toLong)
            .groupingBy { it }
            .eachCount()
            .entries.sortedByDescending { it.value }
            .take(3)
            .map { it.key }
            .reduce { acc, n -> acc * n }

    override fun computePart2(input: String) =
        input.lines().map(String::toLong)
            .groupingBy { it }
            .eachCount()
            .entries.sortedBy { it.value }
            .take(3)
            .map { it.key }
            .reduce { acc, n -> acc * n }

}