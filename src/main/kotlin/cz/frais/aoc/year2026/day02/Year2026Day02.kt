package cz.frais.aoc.year2026.day02

import cz.frais.aoc.AdventOfCodeDaySolution

object Year2026Day02 : AdventOfCodeDaySolution {

    private val WAYPOINTS = listOf('r', 'o', 'y', 'g', 'b', 'v')

    override fun computePart1(input: String): Long {
        var distance = 0L
        var current = 0

        for (char in input) {
            val target = WAYPOINTS.indexOf(char)
            distance += (target - current - 1).mod(WAYPOINTS.size) + 1
            current = target
        }
        return distance
    }

    override fun computePart2(input: String): Long {
        val remaining = input.map { WAYPOINTS.indexOf(it) }.toMutableList()
        var current = 0
        var distance = 0L

        while (remaining.isNotEmpty()) {
            val next = remaining.maxBy { (it - current - 1).mod(WAYPOINTS.size) + 1 }
            distance += (next - current - 1).mod(WAYPOINTS.size) + 1
            remaining.remove(next)
            current = next
        }
        return distance
    }

}