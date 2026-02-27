import React, { useMemo } from 'react';
import { XYChart, Tooltip, AnimatedGrid, AnimatedAxis } from '@visx/xychart';
import type { FigureSpec, AxisSpec } from './types';
import SeriesRenderer from './components/SeriesRenderer';
import TooltipRenderer from './components/TooltipRenderer';
import StatsSeries from './components/StatsSeries';
import { 
  lightTheme, 
  darkTheme, 
  chartStyles, 
  layoutDefaults,
  PRISM_COLORS,
} from './theme';

interface AppProps {
  figureSpec: FigureSpec;
}

// Error boundary for catching rendering errors
class ErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { hasError: boolean; error: Error | null }
> {
  constructor(props: { children: React.ReactNode }) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error: Error) {
    return { hasError: true, error };
  }

  render() {
    if (this.state.hasError) {
      return (
        <div style={{
          padding: '24px',
          color: '#DC2626',
          fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
          backgroundColor: '#FEF2F2',
          border: '1px solid #FECACA',
          borderRadius: '12px',
          fontSize: '14px',
        }}>
          <div style={{ fontWeight: 600, marginBottom: '8px' }}>
            ⚠️ Chart Rendering Error
          </div>
          <div style={{ color: '#7F1D1D', fontFamily: 'monospace', fontSize: '12px' }}>
            {this.state.error?.message || 'Unknown error'}
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

function inferScaleConfig(
  data: Record<string, unknown>[],
  column: string | undefined,
  axisSpec?: AxisSpec,
  chartType?: string
) {
  if (!column) return { type: 'linear' as const };

  if (axisSpec?.type) {
    if (axisSpec.type === 'log') {
      return { type: 'log' as const, ...(axisSpec.range && { domain: axisSpec.range }) };
    }
    if (axisSpec.type === 'band') {
      return { type: 'band' as const, padding: chartStyles.bar.padding };
    }
    return { type: axisSpec.type as 'linear', ...(axisSpec.range && { domain: axisSpec.range }) };
  }

  // For bar/histogram, x-axis should be band scale for categorical data
  if ((chartType === 'bar' || chartType === 'histogram' || chartType === 'box' || chartType === 'violin') && column) {
    const firstValue = data[0]?.[column];
    if (typeof firstValue === 'string') {
      return { type: 'band' as const, padding: chartStyles.bar.padding };
    }
  }

  // Infer from first value
  const firstValue = data[0]?.[column];
  if (typeof firstValue === 'string') {
    return { type: 'band' as const, padding: chartStyles.bar.padding };
  }
  if (firstValue instanceof Date || (typeof firstValue === 'string' && !isNaN(Date.parse(firstValue)))) {
    return { type: 'time' as const };
  }
  return { type: 'linear' as const };
}

export default function App({ figureSpec }: AppProps) {
  const { data, traces, layout, chartType } = figureSpec;

  const isDark = layout.theme === 'dark';
  const width = layout.width ?? layoutDefaults.width;
  const height = layout.height ?? layoutDefaults.height;
  const margin = layout.margin ?? layoutDefaults.margin;
  const colorSequence = layout.colorSequence ?? PRISM_COLORS;
  const theme = isDark ? darkTheme : lightTheme;
  const styles = isDark ? chartStyles.container.dark : chartStyles.container.light;
  const titleStyles = isDark ? chartStyles.title.dark : chartStyles.title.light;
  const crosshairStyles = isDark ? chartStyles.crosshair.dark : chartStyles.crosshair.light;

  // For stats charts (box/violin), we need to determine axes differently
  const isStatsChart = chartType === 'box' || chartType === 'violin';

  const xScaleConfig = useMemo(() => {
    if (isStatsChart) {
      return { type: 'band' as const, padding: 0.4 };
    }
    return inferScaleConfig(data, traces[0]?.x, layout.xaxis, chartType);
  }, [data, traces, layout.xaxis, chartType, isStatsChart]);

  const yScaleConfig = useMemo(() => {
    if (isStatsChart) {
      return { type: 'linear' as const, nice: true };
    }
    const config = inferScaleConfig(data, traces[0]?.y, layout.yaxis, chartType);
    return { ...config, nice: true };
  }, [data, traces, layout.yaxis, chartType, isStatsChart]);

  return (
    <ErrorBoundary>
      <div
        style={{
          fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
          background: styles.background,
          borderRadius: styles.borderRadius,
          boxShadow: styles.boxShadow,
          border: styles.border,
          padding: '16px 20px 20px 20px',
          display: 'inline-block',
        }}
      >
        {layout.title && (
          <h3
            style={{
              textAlign: 'center',
              margin: '0 0 16px 0',
              padding: 0,
              ...titleStyles,
            }}
          >
            {layout.title}
          </h3>
        )}

        <XYChart
          width={width}
          height={height}
          margin={margin}
          xScale={xScaleConfig}
          yScale={yScaleConfig}
          theme={theme}
        >
          {/* Background gradient for depth */}
          <defs>
            <linearGradient id="grid-gradient" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stopColor={isDark ? '#1E293B' : '#F8FAFC'} stopOpacity="0.5" />
              <stop offset="100%" stopColor={isDark ? '#0F172A' : '#FFFFFF'} stopOpacity="0" />
            </linearGradient>
          </defs>
          
          {/* Subtle background */}
          <rect
            x={margin.left}
            y={margin.top}
            width={width - margin.left - margin.right}
            height={height - margin.top - margin.bottom}
            fill="url(#grid-gradient)"
          />

          {layout.showGrid !== false && (
            <AnimatedGrid
              columns={true}
              rows={true}
              numTicks={6}
              lineStyle={{
                stroke: isDark ? '#1E293B' : '#E2E8F0',
                strokeWidth: 1,
              }}
            />
          )}

          <AnimatedAxis
            orientation="bottom"
            label={layout.xaxis?.title}
            numTicks={6}
            tickLabelProps={{
              fontSize: 11,
              fontWeight: 500,
              fill: isDark ? '#94A3B8' : '#64748B',
              fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
            }}
            labelProps={{
              fontSize: 12,
              fontWeight: 600,
              fill: isDark ? '#CBD5E1' : '#475569',
              fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
              dy: 8,
            }}
          />
          <AnimatedAxis
            orientation="left"
            label={layout.yaxis?.title}
            numTicks={6}
            tickLabelProps={{
              fontSize: 11,
              fontWeight: 500,
              fill: isDark ? '#94A3B8' : '#64748B',
              fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
            }}
            labelProps={{
              fontSize: 12,
              fontWeight: 600,
              fill: isDark ? '#CBD5E1' : '#475569',
              fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
              dx: -8,
            }}
          />

          {/* Render stats charts (box/violin) separately */}
          {isStatsChart ? (
            <StatsSeries
              chartType={chartType as 'box' | 'violin'}
              traces={traces}
              colorSequence={colorSequence}
            />
          ) : (
            /* Render regular series */
            traces.map((trace, i) => (
              <SeriesRenderer
                key={trace.name || `trace-${i}`}
                chartType={chartType}
                trace={trace}
                data={data}
                colorSequence={colorSequence}
                traceIndex={i}
              />
            ))
          )}

          {layout.showTooltip !== false && (
            <Tooltip
              snapTooltipToDatumX
              snapTooltipToDatumY
              showVerticalCrosshair
              showSeriesGlyphs
              verticalCrosshairStyle={crosshairStyles}
              glyphStyle={{
                fill: isDark ? '#1E293B' : '#FFFFFF',
                strokeWidth: 2,
              }}
              renderTooltip={({ tooltipData, colorScale }) => (
                <TooltipRenderer
                  tooltipData={tooltipData ?? null}
                  colorScale={colorScale}
                  hoverData={layout.hoverData}
                  isDark={isDark}
                />
              )}
            />
          )}
        </XYChart>
      </div>
    </ErrorBoundary>
  );
}
