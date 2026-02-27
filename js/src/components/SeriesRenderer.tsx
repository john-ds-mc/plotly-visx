import { useMemo } from 'react';
import {
  AnimatedLineSeries,
  AnimatedAreaSeries,
  AnimatedBarSeries,
  AnimatedGlyphSeries,
} from '@visx/xychart';
import { curveMonotoneX, curveLinear, curveStep, curveBasis } from '@visx/curve';
import type { ChartType, TraceSpec } from '../types';
import { chartStyles, colorWithOpacity } from '../theme';

interface SeriesRendererProps {
  chartType: ChartType;
  trace: TraceSpec;
  data: Record<string, unknown>[];
  colorSequence: string[];
  traceIndex: number;
}

// Map curve names to visx curve functions
const curveMap = {
  linear: curveLinear,
  monotone: curveMonotoneX,
  step: curveStep,
  basis: curveBasis,
};

export default function SeriesRenderer({
  chartType,
  trace,
  data,
  colorSequence,
  traceIndex,
}: SeriesRendererProps) {
  // Filter data to only include this trace's data points
  const traceData = useMemo(() => {
    if (trace.dataIndices && trace.dataIndices.length > 0) {
      return trace.dataIndices.map(i => data[i]);
    }
    return data;
  }, [data, trace.dataIndices]);

  // Create accessors from column names
  const xAccessor = useMemo(() => (d: Record<string, unknown>) => d[trace.x], [trace.x]);
  const yAccessor = useMemo(() => (d: Record<string, unknown>) => d[trace.y], [trace.y]);

  // Determine color
  const color = trace.staticColor || colorSequence[traceIndex % colorSequence.length];
  const dataKey = trace.name || `series-${traceIndex}`;
  
  // Get curve function
  const curve = curveMap[trace.curve || 'monotone'] || curveMonotoneX;

  switch (chartType) {
    case 'scatter':
      return (
        <AnimatedGlyphSeries
          dataKey={dataKey}
          data={traceData}
          xAccessor={xAccessor}
          yAccessor={yAccessor}
          colorAccessor={() => color}
          size={typeof trace.size === 'number' ? trace.size : chartStyles.glyph.defaultSize}
          renderGlyph={({ x, y, size, color: glyphColor }) => (
            <g>
              {/* Glow effect */}
              <circle
                cx={x}
                cy={y}
                r={size + 2}
                fill={colorWithOpacity(glyphColor as string, 0.15)}
              />
              {/* Main point */}
              <circle
                cx={x}
                cy={y}
                r={size}
                fill={glyphColor}
                stroke="white"
                strokeWidth={1.5}
                style={{
                  filter: 'drop-shadow(0 1px 2px rgba(0, 0, 0, 0.1))',
                }}
              />
            </g>
          )}
        />
      );

    case 'line':
      return (
        <>
          <AnimatedLineSeries
            dataKey={dataKey}
            data={traceData}
            xAccessor={xAccessor}
            yAccessor={yAccessor}
            stroke={color}
            strokeWidth={trace.strokeWidth ?? chartStyles.line.strokeWidth}
            curve={curve}
            strokeLinecap="round"
            strokeLinejoin="round"
          />
          {trace.showMarkers && (
            <AnimatedGlyphSeries
              dataKey={`${dataKey}-markers`}
              data={traceData}
              xAccessor={xAccessor}
              yAccessor={yAccessor}
              colorAccessor={() => color}
              size={4}
              renderGlyph={({ x, y, color: glyphColor }) => (
                <circle
                  cx={x}
                  cy={y}
                  r={4}
                  fill={glyphColor}
                  stroke="white"
                  strokeWidth={1.5}
                />
              )}
            />
          )}
        </>
      );

    case 'area':
      return (
        <>
          {/* Gradient definition */}
          <defs>
            <linearGradient 
              id={`area-gradient-${traceIndex}`} 
              x1="0%" 
              y1="0%" 
              x2="0%" 
              y2="100%"
            >
              <stop 
                offset="0%" 
                stopColor={color} 
                stopOpacity={trace.fillOpacity ?? chartStyles.area.fillOpacity} 
              />
              <stop 
                offset="100%" 
                stopColor={color} 
                stopOpacity={0.02} 
              />
            </linearGradient>
          </defs>
          <AnimatedAreaSeries
            dataKey={dataKey}
            data={traceData}
            xAccessor={xAccessor}
            yAccessor={yAccessor}
            fill={`url(#area-gradient-${traceIndex})`}
            stroke={color}
            strokeWidth={trace.strokeWidth ?? chartStyles.area.strokeWidth}
            curve={curve}
          />
        </>
      );

    case 'bar':
    case 'histogram':
      return (
        <AnimatedBarSeries
          dataKey={dataKey}
          data={traceData}
          xAccessor={xAccessor}
          yAccessor={yAccessor}
          colorAccessor={() => color}
          radius={chartStyles.bar.borderRadius}
          radiusTop
        />
      );

    default:
      console.warn(`Unknown chart type: ${chartType}`);
      return null;
  }
}
