package cz.frais.aoc.year2026.day03

import cz.frais.aoc.AdventOfCodeDaySolution
import cz.frais.aoc.structures.Position
import cz.frais.aoc.structures.Table

object Year2026Day03 : AdventOfCodeDaySolution {

    private const val SQUARE_VERTEX_SYMBOL = '#'

    fun countSquaresFromTopLeft(table: Table<Char>, position: Position): Int {
        if (table.valueAt(position) != SQUARE_VERTEX_SYMBOL) {
            return 0
        }
        var squaresFound = 0
        var edgeLength = 1
        while (position.x + edgeLength < table.width() && position.y + edgeLength < table.height()) {
            if (table.valueAt(Position(position.x + edgeLength, position.y)) == SQUARE_VERTEX_SYMBOL
                && table.valueAt(Position(position.x, position.y + edgeLength)) == SQUARE_VERTEX_SYMBOL
                && table.valueAt(Position(position.x + edgeLength, position.y + edgeLength)) == SQUARE_VERTEX_SYMBOL
            ) {
                squaresFound++
            }
            edgeLength++
        }
        return squaresFound
    }

    fun countRotatedSquares(table: Table<Char>, position: Position): Int {
        if (table.valueAt(position) != SQUARE_VERTEX_SYMBOL) {
            return 0
        }
        var squaresFound = 0
        var edgeLength = 1
        while (edgeLength <= table.width() - 1) {
            for (xDiff in 1..edgeLength) {
                val yDiff = edgeLength - xDiff
                val edgeB = Position(position.x + xDiff, position.y + yDiff)
                val edgeC = Position(position.x - yDiff, position.y + xDiff)
                val edgeD = Position(edgeC.x + xDiff, edgeC.y + yDiff)
                if (table.inTable(edgeB) && table.valueAt(edgeB) == SQUARE_VERTEX_SYMBOL
                    && table.inTable(edgeC) && table.valueAt(edgeC) == SQUARE_VERTEX_SYMBOL
                    && table.inTable(edgeD) && table.valueAt(edgeD) == SQUARE_VERTEX_SYMBOL
                ) {
                    squaresFound++
                }
            }
            edgeLength++
        }
        return squaresFound
    }

    override fun computePart1(input: String): Long {
        val table = Table(input) { it }
        var squares = 0
        for (y in 0 until table.height()) {
            for (x in 0 until table.width()) {
                squares += countSquaresFromTopLeft(table, Position(x, y))
            }
        }
        return squares.toLong()
    }

    override fun computePart2(input: String): Long {
        val table = Table(input) { it }
        var squares = 0
        for (y in 0 until table.height()) {
            for (x in 0 until table.width()) {
                squares += countRotatedSquares(table, Position(x, y))
            }
        }
        return squares.toLong()
    }

}