// Figure specification - the bridge between Python and JavaScript

export type ChartType = 'scatter' | 'line' | 'bar' | 'histogram' | 'area' | 'box' | 'violin';

export interface FigureSpec {
  chartType: ChartType;
  data: Record<string, unknown>[];
  traces: TraceSpec[];
  layout: LayoutSpec;
}

export interface TraceSpec {
  name: string;
  x: string;
  y: string;
  dataIndices: number[];
  staticColor: string;
  opacity?: number;
  size?: string | number;
  symbol?: string;
  // Line/area specific
  curve?: 'linear' | 'monotone' | 'step' | 'basis';
  strokeWidth?: number;
  fillOpacity?: number;
  showMarkers?: boolean;
  // Bar specific
  horizontal?: boolean;
  // Stats (for box/violin)
  stats?: StatsSpec[];
}

export interface StatsSpec {
  category: string;
  min: number;
  q1: number;
  median: number;
  q3: number;
  max: number;
  outliers: number[];
  mean?: number;
  // For violin
  density?: Array<{ value: number; density: number }>;
}

export interface LayoutSpec {
  width?: number;
  height?: number;
  margin?: { top: number; right: number; bottom: number; left: number };
  title?: string;
  xaxis?: AxisSpec;
  yaxis?: AxisSpec;
  showGrid?: boolean;
  showTooltip?: boolean;
  hoverData?: string[];
  colorSequence?: string[];
  theme?: 'light' | 'dark';
}

export interface AxisSpec {
  title?: string;
  type?: 'linear' | 'log' | 'band' | 'time';
  range?: [number, number];
  tickFormat?: string;
  showGrid?: boolean;
}

// Default values - using refined layout proportions
export const DEFAULT_LAYOUT: Required<Omit<LayoutSpec, 'title' | 'colorSequence' | 'hoverData'>> = {
  width: 720,
  height: 420,
  margin: { top: 32, right: 24, bottom: 48, left: 56 },
  xaxis: { type: 'linear' },
  yaxis: { type: 'linear' },
  showGrid: true,
  showTooltip: true,
  theme: 'light',
};

// Prism color palette - sophisticated, accessible, visually harmonious
export const DEFAULT_COLORS = [
  '#6366F1', // Indigo - primary, trustworthy
  '#F59E0B', // Amber - warm accent
  '#10B981', // Emerald - positive/growth
  '#EC4899', // Pink - attention
  '#8B5CF6', // Violet - secondary
  '#06B6D4', // Cyan - cool accent
  '#F97316', // Orange - energy
  '#84CC16', // Lime - fresh
  '#EF4444', // Red - alert/negative
  '#14B8A6', // Teal - calm
];
