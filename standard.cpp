#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using std::array;
using std::int64_t;
using std::string;
using std::vector;

static constexpr int kMod = 998244353;
static constexpr int kPrimitiveRoot = 3;

/**
 * @brief Adds two values modulo kMod.
 *
 * @param leftValue The first addend.
 * @param rightValue The second addend.
 * @return (leftValue + rightValue) mod kMod.
 */
static inline int addMod(int leftValue, int rightValue) {
    int result = leftValue + rightValue;
    if (result >= kMod) {
        result -= kMod;
    }
    return result;
}

/**
 * @brief Subtracts two values modulo kMod.
 *
 * @param leftValue The minuend.
 * @param rightValue The subtrahend.
 * @return (leftValue - rightValue) mod kMod.
 */
static inline int subMod(int leftValue, int rightValue) {
    int result = leftValue - rightValue;
    if (result < 0) {
        result += kMod;
    }
    return result;
}

/**
 * @brief Multiplies two values modulo kMod.
 *
 * @param leftValue The first factor.
 * @param rightValue The second factor.
 * @return (leftValue * rightValue) mod kMod.
 */
static inline int mulMod(int64_t leftValue, int64_t rightValue) {
    return static_cast<int>((leftValue * rightValue) % kMod);
}

/**
 * @brief Computes base^exponent modulo kMod.
 *
 * @param base The base integer.
 * @param exponent The exponent (non-negative).
 * @return base^exponent modulo kMod.
 */
static int modPow(int base, int64_t exponent) {
    int64_t result = 1;
    int64_t current = base % kMod;
    while (exponent > 0) {
        if ((exponent & 1LL) != 0) {
            result = (result * current) % kMod;
        }
        current = (current * current) % kMod;
        exponent >>= 1LL;
    }
    return static_cast<int>(result);
}

/**
 * @brief Fixed-size Number Theoretic Transform for size 2^16.
 *
 * Supports in-place forward and inverse transforms and convolution.
 */
class NumberTheoreticTransform {
public:
    static constexpr int kTransformSize = 1 << 16;
    static constexpr int kLogSize = 16;

    /**
     * @brief Constructs an NTT instance with precomputed roots and bit-reversal indices.
     */
    NumberTheoreticTransform() {
        bitReversalIndex.assign(kTransformSize, 0);
        for (int index = 1; index < kTransformSize; index++) {
            bitReversalIndex[index] = (bitReversalIndex[index >> 1] >> 1) | ((index & 1) << (kLogSize - 1));
        }

        int primitiveRootPower = modPow(kPrimitiveRoot, (kMod - 1) / kTransformSize);
        int inverseRootPower = modPow(primitiveRootPower, kMod - 2);

        roots.assign(kTransformSize, 1);
        inverseRoots.assign(kTransformSize, 1);
        for (int index = 1; index < kTransformSize; index++) {
            roots[index] = mulMod(roots[index - 1], primitiveRootPower);
            inverseRoots[index] = mulMod(inverseRoots[index - 1], inverseRootPower);
        }

        inverseTransformSize = modPow(kTransformSize, kMod - 2);
    }

    /**
     * @brief Performs an in-place NTT transform.
     *
     * @param values Array of size kTransformSize.
     * @param invert If true, computes inverse transform; otherwise forward.
     */
    void transform(vector<int>& values, bool invert) const {
        for (int index = 0; index < kTransformSize; index++) {
            int reversedIndex = bitReversalIndex[index];
            if (index < reversedIndex) {
                std::swap(values[index], values[reversedIndex]);
            }
        }

        for (int length = 2; length <= kTransformSize; length <<= 1) {
            int halfLength = length >> 1;
            int step = kTransformSize / length;
            for (int blockStart = 0; blockStart < kTransformSize; blockStart += length) {
                for (int offset = 0; offset < halfLength; offset++) {
                    int rootValue = invert ? inverseRoots[offset * step] : roots[offset * step];
                    int leftValue = values[blockStart + offset];
                    int rightValue = mulMod(values[blockStart + offset + halfLength], rootValue);

                    values[blockStart + offset] = addMod(leftValue, rightValue);
                    values[blockStart + offset + halfLength] = subMod(leftValue, rightValue);
                }
            }
        }

        if (invert) {
            for (int& value : values) {
                value = mulMod(value, inverseTransformSize);
            }
        }
    }

    /**
     * @brief Computes convolution of leftValues and rightValues in-place.
     *
     * @param leftValues Array of size kTransformSize; overwritten with the convolution result.
     * @param rightValues Array of size kTransformSize; overwritten during computation.
     */
    void convolve(vector<int>& leftValues, vector<int>& rightValues) const {
        transform(leftValues, false);
        transform(rightValues, false);
        for (int index = 0; index < kTransformSize; index++) {
            leftValues[index] = mulMod(leftValues[index], rightValues[index]);
        }
        transform(leftValues, true);
    }

private:
    vector<int> bitReversalIndex;
    vector<int> roots;
    vector<int> inverseRoots;
    int inverseTransformSize;
};

/**
 * @brief Reads input, counts mission-stable ordered triples, and prints the result modulo kMod.
 *
 * @return Exit status code.
 */
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int numberTiles = 0;
    std::cin >> numberTiles;

    vector<string> tileStrings(numberTiles);
    for (int tileIndex = 0; tileIndex < numberTiles; tileIndex++) {
        std::cin >> tileStrings[tileIndex];
    }

    static constexpr int kShift = 45;
    static constexpr int kCoordinateRange = 91;
    static constexpr int kImbalanceStateCount = kCoordinateRange * kCoordinateRange;
    static constexpr int kEncodingBase = 256;
    static constexpr int kRemainderClasses = 7;

    array<vector<array<int, 3>>, 16> lengthPatterns;
    for (int totalLength : {3, 6, 9, 12, 15}) {
        for (int lengthA = 1; lengthA <= 5; lengthA++) {
            for (int lengthB = 1; lengthB <= 5; lengthB++) {
                int lengthC = totalLength - lengthA - lengthB;
                if (1 <= lengthC && lengthC <= 5) {
                    lengthPatterns[totalLength].push_back({lengthA, lengthB, lengthC});
                }
            }
        }
    }

    int omega = modPow(kPrimitiveRoot, (kMod - 1) / kRemainderClasses);
    int inverseSeven = modPow(7, kMod - 2);

    int omegaPowers[kRemainderClasses][kRemainderClasses];
    for (int filterIndex = 0; filterIndex < kRemainderClasses; filterIndex++) {
        for (int remainderValue = 0; remainderValue < kRemainderClasses; remainderValue++) {
            omegaPowers[filterIndex][remainderValue] = modPow(omega, 1LL * filterIndex * remainderValue);
        }
    }

    NumberTheoreticTransform ntt;
    int64_t finalAnswer = 0;

    for (int totalLength : {3, 6, 9, 12, 15}) {
        int segmentLength = totalLength / 3;

        int power10Modulo7[5];
        power10Modulo7[0] = 1 % 7;
        for (int exponentIndex = 1; exponentIndex < 5; exponentIndex++) {
            power10Modulo7[exponentIndex] = (power10Modulo7[exponentIndex - 1] * 10) % 7;
        }

        int middleWeights[5] = {0, 0, 0, 0, 0};
        for (int middlePosition = 0; middlePosition < segmentLength; middlePosition++) {
            middleWeights[middlePosition] = power10Modulo7[segmentLength - 1 - middlePosition];
        }

        vector<int> placementCounts[6][16];
        int64_t placementTotals[6][16] = {};

        for (int tileLength = 1; tileLength <= 5; tileLength++) {
            for (int startPosition = 0; startPosition <= 15; startPosition++) {
                placementCounts[tileLength][startPosition].assign(kImbalanceStateCount * kRemainderClasses, 0);
            }
        }

        for (const string& tileValue : tileStrings) {
            int tileLength = static_cast<int>(tileValue.size());
            if (tileLength > totalLength) {
                continue;
            }

            for (int startPosition = 0; startPosition + tileLength <= totalLength; startPosition++) {
                int segmentSum1 = 0;
                int segmentSum2 = 0;
                int segmentSum3 = 0;
                int middleRemainder = 0;

                for (int digitOffset = 0; digitOffset < tileLength; digitOffset++) {
                    int digitValue = tileValue[digitOffset] - '0';
                    int absolutePosition = startPosition + digitOffset;

                    if (absolutePosition < segmentLength) {
                        segmentSum1 += digitValue;
                    } else if (absolutePosition < 2 * segmentLength) {
                        segmentSum2 += digitValue;
                        int middleIndex = absolutePosition - segmentLength;
                        middleRemainder = (middleRemainder + digitValue * middleWeights[middleIndex]) % 7;
                    } else {
                        segmentSum3 += digitValue;
                    }
                }

                int imbalance1 = segmentSum1 - segmentSum2;
                int imbalance2 = segmentSum2 - segmentSum3;

                int shifted1 = imbalance1 + kShift;
                int shifted2 = imbalance2 + kShift;
                int imbalanceCell = shifted1 + kCoordinateRange * shifted2;

                int combinedIndex = imbalanceCell * kRemainderClasses + middleRemainder;
                placementCounts[tileLength][startPosition][combinedIndex] = addMod(
                    placementCounts[tileLength][startPosition][combinedIndex], 1
                );
                placementTotals[tileLength][startPosition] += 1;
            }
        }

        vector<int> leftEncodedWeights(NumberTheoreticTransform::kTransformSize, 0);
        vector<int> rightEncodedWeights(NumberTheoreticTransform::kTransformSize, 0);

        for (const auto& pattern : lengthPatterns[totalLength]) {
            int lengthA = pattern[0];
            int lengthB = pattern[1];
            int lengthC = pattern[2];

            int startA = 0;
            int startB = lengthA;
            int startC = lengthA + lengthB;

            if (placementTotals[lengthA][startA] == 0 ||
                placementTotals[lengthB][startB] == 0 ||
                placementTotals[lengthC][startC] == 0) {
                continue;
            }

            int sumOverFilters = 0;

            for (int filterIndex = 0; filterIndex < kRemainderClasses; filterIndex++) {
                std::fill(leftEncodedWeights.begin(), leftEncodedWeights.end(), 0);
                std::fill(rightEncodedWeights.begin(), rightEncodedWeights.end(), 0);

                for (int imbalanceCell = 0; imbalanceCell < kImbalanceStateCount; imbalanceCell++) {
                    int64_t weightedA = 0;
                    int64_t weightedB = 0;
                    int baseOffset = imbalanceCell * kRemainderClasses;

                    for (int remainderValue = 0; remainderValue < kRemainderClasses; remainderValue++) {
                        weightedA += 1LL * placementCounts[lengthA][startA][baseOffset + remainderValue] *
                                     omegaPowers[filterIndex][remainderValue];
                        weightedB += 1LL * placementCounts[lengthB][startB][baseOffset + remainderValue] *
                                     omegaPowers[filterIndex][remainderValue];
                    }

                    int encodedWeightA = static_cast<int>(weightedA % kMod);
                    int encodedWeightB = static_cast<int>(weightedB % kMod);

                    int shifted1 = imbalanceCell % kCoordinateRange;
                    int shifted2 = imbalanceCell / kCoordinateRange;
                    int encodedIndex = shifted1 + kEncodingBase * shifted2;

                    if (encodedWeightA != 0) {
                        leftEncodedWeights[encodedIndex] = encodedWeightA;
                    }
                    if (encodedWeightB != 0) {
                        rightEncodedWeights[encodedIndex] = encodedWeightB;
                    }
                }

                vector<int> convolutionRight = rightEncodedWeights;
                ntt.convolve(leftEncodedWeights, convolutionRight);

                int64_t filterContribution = 0;

                for (int imbalanceCell = 0; imbalanceCell < kImbalanceStateCount; imbalanceCell++) {
                    int64_t weightedC = 0;
                    int baseOffset = imbalanceCell * kRemainderClasses;

                    for (int remainderValue = 0; remainderValue < kRemainderClasses; remainderValue++) {
                        weightedC += 1LL * placementCounts[lengthC][startC][baseOffset + remainderValue] *
                                     omegaPowers[filterIndex][remainderValue];
                    }

                    int encodedWeightC = static_cast<int>(weightedC % kMod);
                    if (encodedWeightC == 0) {
                        continue;
                    }

                    int shiftedC1 = imbalanceCell % kCoordinateRange;
                    int shiftedC2 = imbalanceCell / kCoordinateRange;

                    int targetShifted1 = 3 * kShift - shiftedC1;
                    int targetShifted2 = 3 * kShift - shiftedC2;
                    int targetIndex = targetShifted1 + kEncodingBase * targetShifted2;

                    filterContribution = (filterContribution + 1LL * leftEncodedWeights[targetIndex] * encodedWeightC) % kMod;
                }

                sumOverFilters = addMod(sumOverFilters, static_cast<int>(filterContribution));
            }

            int patternContribution = mulMod(sumOverFilters, inverseSeven);
            finalAnswer += patternContribution;
            finalAnswer %= kMod;
        }
    }

    std::cout << (finalAnswer % kMod) << "\n";
    return 0;
}