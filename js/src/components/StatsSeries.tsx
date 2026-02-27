import { useMemo, useContext } from 'react';
import { DataContext } from '@visx/xychart';
import type { TraceSpec, StatsSpec } from '../types';
import { colorWithOpacity } from '../theme';

interface StatsSeriesProps {
  chartType: 'box' | 'violin';
  traces: TraceSpec[];
  colorSequence: string[];
}

interface EnrichedStat extends StatsSpec {
  color: string;
  traceName: string;
}

export default function StatsSeries({
  chartType,
  traces,
  colorSequence,
}: StatsSeriesProps) {
  const { xScale, yScale, innerWidth, margin } = useContext(DataContext);

  // Combine all stats from traces
  const allStats = useMemo(() => {
    const stats: EnrichedStat[] = [];
    traces.forEach((trace, traceIndex) => {
      if (trace.stats) {
        trace.stats.forEach((stat) => {
          stats.push({
            ...stat,
            color: trace.staticColor || colorSequence[traceIndex % colorSequence.length],
            traceName: trace.name,
          });
        });
      }
    });
    return stats;
  }, [traces, colorSequence]);

  if (allStats.length === 0 || !xScale || !yScale || !innerWidth) {
    return null;
  }

  const mLeft = margin?.left ?? 56;

  // Get band width for positioning
  const getBandWidth = () => {
    if ('bandwidth' in xScale) {
      return (xScale as any).bandwidth();
    }
    // Fallback for non-band scales
    return (innerWidth ?? 600) / (allStats.length || 1) * 0.6;
  };

  const bandwidth = getBandWidth();
  const boxWidth = Math.min(bandwidth * 0.6, 60); // Cap box width

  return (
    <g className="stats-series">
      {allStats.map((stat, i) => {
        // Get x position
        let xPos: number;
        if ('bandwidth' in xScale) {
          xPos = (xScale as any)(stat.category) + bandwidth / 2;
        } else {
          xPos = mLeft + (i + 0.5) * ((innerWidth ?? 600) / allStats.length);
        }

        // Get y positions
        const yMin = yScale(stat.min) as number;
        const yQ1 = yScale(stat.q1) as number;
        const yMedian = yScale(stat.median) as number;
        const yQ3 = yScale(stat.q3) as number;
        const yMax = yScale(stat.max) as number;
        const yMean = stat.mean !== undefined ? yScale(stat.mean) as number : null;

        if (chartType === 'box') {
          return (
            <BoxPlot
              key={`box-${i}`}
              x={xPos}
              yMin={yMin}
              yQ1={yQ1}
              yMedian={yMedian}
              yQ3={yQ3}
              yMax={yMax}
              yMean={yMean}
              width={boxWidth}
              color={stat.color}
              outliers={stat.outliers}
              yScale={yScale}
            />
          );
        } else {
          return (
            <ViolinPlot
              key={`violin-${i}`}
              x={xPos}
              yMin={yMin}
              yMax={yMax}
              yMedian={yMedian}
              width={boxWidth}
              color={stat.color}
              density={stat.density || []}
              yScale={yScale}
            />
          );
        }
      })}
    </g>
  );
}

/**
 * Beautiful box plot component
 */
interface BoxPlotProps {
  x: number;
  yMin: number;
  yQ1: number;
  yMedian: number;
  yQ3: number;
  yMax: number;
  yMean: number | null;
  width: number;
  color: string;
  outliers: number[];
  yScale: any;
}

function BoxPlot({ x, yMin, yQ1, yMedian, yQ3, yMax, yMean, width, color, outliers, yScale }: BoxPlotProps) {
  const halfWidth = width / 2;
  const whiskerWidth = width * 0.3;

  return (
    <g className="box-plot">
      {/* Box gradient definition */}
      <defs>
        <linearGradient id={`box-gradient-${x}`} x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor={color} stopOpacity="0.2" />
          <stop offset="50%" stopColor={color} stopOpacity="0.15" />
          <stop offset="100%" stopColor={color} stopOpacity="0.2" />
        </linearGradient>
      </defs>

      {/* Whisker line (min to max) */}
      <line
        x1={x}
        y1={yMin}
        x2={x}
        y2={yMax}
        stroke={color}
        strokeWidth={1.5}
        strokeDasharray="4 2"
        opacity={0.6}
      />

      {/* Min whisker cap */}
      <line
        x1={x - whiskerWidth}
        y1={yMin}
        x2={x + whiskerWidth}
        y2={yMin}
        stroke={color}
        strokeWidth={2}
        strokeLinecap="round"
      />

      {/* Max whisker cap */}
      <line
        x1={x - whiskerWidth}
        y1={yMax}
        x2={x + whiskerWidth}
        y2={yMax}
        stroke={color}
        strokeWidth={2}
        strokeLinecap="round"
      />

      {/* IQR Box */}
      <rect
        x={x - halfWidth}
        y={yQ3}
        width={width}
        height={yQ1 - yQ3}
        fill={`url(#box-gradient-${x})`}
        stroke={color}
        strokeWidth={2}
        rx={4}
        ry={4}
      />

      {/* Median line */}
      <line
        x1={x - halfWidth}
        y1={yMedian}
        x2={x + halfWidth}
        y2={yMedian}
        stroke={color}
        strokeWidth={2.5}
        strokeLinecap="round"
      />

      {/* Mean marker (diamond) */}
      {yMean !== null && (
        <g transform={`translate(${x}, ${yMean})`}>
          <polygon
            points="0,-5 4,0 0,5 -4,0"
            fill={color}
            stroke="white"
            strokeWidth={1}
          />
        </g>
      )}

      {/* Outliers */}
      {outliers.map((outlier, i) => {
        const yOutlier = yScale(outlier) as number;
        return (
          <circle
            key={`outlier-${i}`}
            cx={x}
            cy={yOutlier}
            r={3}
            fill="white"
            stroke={color}
            strokeWidth={1.5}
          />
        );
      })}
    </g>
  );
}

/**
 * Beautiful violin plot component
 */
interface ViolinPlotProps {
  x: number;
  yMin: number;
  yMax: number;
  yMedian: number;
  width: number;
  color: string;
  density: Array<{ value: number; density: number }>;
  yScale: any;
}

function ViolinPlot({ x, yMin, yMax, yMedian, width, color, density, yScale }: ViolinPlotProps) {
  const halfWidth = width / 2;

  // If no density data, render a simple box-like shape
  if (!density || density.length === 0) {
    return (
      <g className="violin-plot-fallback">
        <ellipse
          cx={x}
          cy={(yMin + yMax) / 2}
          rx={halfWidth}
          ry={Math.abs(yMax - yMin) / 2}
          fill={colorWithOpacity(color, 0.2)}
          stroke={color}
          strokeWidth={2}
        />
        <line
          x1={x - halfWidth * 0.5}
          y1={yMedian}
          x2={x + halfWidth * 0.5}
          y2={yMedian}
          stroke={color}
          strokeWidth={2}
          strokeLinecap="round"
        />
      </g>
    );
  }

  // Normalize density values
  const maxDensity = Math.max(...density.map(d => d.density));
  
  // Build path for violin shape
  const pathPoints = density.map(d => ({
    y: yScale(d.value) as number,
    width: (d.density / maxDensity) * halfWidth,
  }));

  // Create symmetric violin path
  const rightPath = pathPoints.map((p, i) => 
    `${i === 0 ? 'M' : 'L'} ${x + p.width} ${p.y}`
  ).join(' ');
  
  const leftPath = [...pathPoints].reverse().map((p, i) => 
    `${i === 0 ? 'L' : 'L'} ${x - p.width} ${p.y}`
  ).join(' ');

  const fullPath = `${rightPath} ${leftPath} Z`;

  return (
    <g className="violin-plot">
      {/* Gradient definition */}
      <defs>
        <linearGradient id={`violin-gradient-${x}`} x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor={color} stopOpacity="0.1" />
          <stop offset="50%" stopColor={color} stopOpacity="0.25" />
          <stop offset="100%" stopColor={color} stopOpacity="0.1" />
        </linearGradient>
      </defs>

      {/* Violin shape */}
      <path
        d={fullPath}
        fill={`url(#violin-gradient-${x})`}
        stroke={color}
        strokeWidth={2}
      />

      {/* Center line */}
      <line
        x1={x}
        y1={yMin}
        x2={x}
        y2={yMax}
        stroke={color}
        strokeWidth={1}
        opacity={0.4}
      />

      {/* Median dot */}
      <circle
        cx={x}
        cy={yMedian}
        r={4}
        fill={color}
        stroke="white"
        strokeWidth={1.5}
      />
    </g>
  );
}
