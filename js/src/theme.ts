/**
 * plotly-visx Design System
 * 
 * A sophisticated, accessible color system inspired by modern data visualization
 * best practices. Designed for clarity, aesthetics, and accessibility.
 */

import { buildChartTheme } from '@visx/xychart';

// ============================================================================
// COLOR PALETTES
// ============================================================================

/**
 * Primary color sequence - "Prism"
 * A carefully curated palette with excellent contrast and visual harmony.
 * Each color is optimized for data visualization and accessibility.
 */
export const PRISM_COLORS = [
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

/**
 * Alternative palette - "Ocean"
 * A cooler, more subdued palette for professional/corporate contexts.
 */
export const OCEAN_COLORS = [
  '#3B82F6', // Blue
  '#1D4ED8', // Dark Blue
  '#06B6D4', // Cyan
  '#0891B2', // Dark Cyan
  '#6366F1', // Indigo
  '#4F46E5', // Dark Indigo
  '#8B5CF6', // Violet
  '#7C3AED', // Dark Violet
  '#14B8A6', // Teal
  '#0D9488', // Dark Teal
];

/**
 * Alternative palette - "Sunset"
 * Warm, vibrant palette for presentations and marketing.
 */
export const SUNSET_COLORS = [
  '#F97316', // Orange
  '#EF4444', // Red
  '#EC4899', // Pink
  '#F59E0B', // Amber
  '#FB923C', // Light Orange
  '#F472B6', // Light Pink
  '#FBBF24', // Yellow
  '#F87171', // Light Red
  '#E879F9', // Fuchsia
  '#A855F7', // Purple
];

// ============================================================================
// THEME CONFIGURATION
// ============================================================================

/**
 * Typography system
 */
const typography = {
  fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
  monoFont: '"SF Mono", "Fira Code", "Fira Mono", Menlo, Monaco, Consolas, monospace',
};

/**
 * Light theme - Clean, minimal, professional
 */
export const lightTheme = buildChartTheme({
  backgroundColor: '#FFFFFF',
  colors: PRISM_COLORS,
  tickLength: 4,
  svgLabelSmall: {
    fill: '#64748B',
    fontSize: 11,
    fontWeight: 500,
    fontFamily: typography.fontFamily,
  },
  svgLabelBig: {
    fill: '#334155',
    fontSize: 12,
    fontWeight: 600,
    fontFamily: typography.fontFamily,
  },
  gridColor: '#E2E8F0',
  gridColorDark: '#CBD5E1',
});

/**
 * Dark theme - Elegant, modern, high contrast
 */
export const darkTheme = buildChartTheme({
  backgroundColor: '#0F172A',
  colors: PRISM_COLORS.map(c => adjustColorBrightness(c, 1.1)), // Slightly brighter for dark bg
  tickLength: 4,
  svgLabelSmall: {
    fill: '#94A3B8',
    fontSize: 11,
    fontWeight: 500,
    fontFamily: typography.fontFamily,
  },
  svgLabelBig: {
    fill: '#E2E8F0',
    fontSize: 12,
    fontWeight: 600,
    fontFamily: typography.fontFamily,
  },
  gridColor: '#1E293B',
  gridColorDark: '#334155',
});

// ============================================================================
// STYLING CONSTANTS
// ============================================================================

export const chartStyles = {
  // Container styling
  container: {
    light: {
      background: 'linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%)',
      borderRadius: '12px',
      boxShadow: '0 1px 3px rgba(0, 0, 0, 0.05), 0 1px 2px rgba(0, 0, 0, 0.1)',
      border: '1px solid #E2E8F0',
    },
    dark: {
      background: 'linear-gradient(180deg, #1E293B 0%, #0F172A 100%)',
      borderRadius: '12px',
      boxShadow: '0 4px 6px rgba(0, 0, 0, 0.3), 0 1px 3px rgba(0, 0, 0, 0.2)',
      border: '1px solid #334155',
    },
  },
  
  // Title styling
  title: {
    light: {
      color: '#1E293B',
      fontSize: '16px',
      fontWeight: 600,
      letterSpacing: '-0.01em',
    },
    dark: {
      color: '#F1F5F9',
      fontSize: '16px',
      fontWeight: 600,
      letterSpacing: '-0.01em',
    },
  },
  
  // Tooltip styling (glassmorphism)
  tooltip: {
    light: {
      background: 'rgba(255, 255, 255, 0.95)',
      backdropFilter: 'blur(8px)',
      borderRadius: '8px',
      boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
      border: '1px solid rgba(226, 232, 240, 0.8)',
      padding: '12px 16px',
    },
    dark: {
      background: 'rgba(30, 41, 59, 0.95)',
      backdropFilter: 'blur(8px)',
      borderRadius: '8px',
      boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -1px rgba(0, 0, 0, 0.2)',
      border: '1px solid rgba(51, 65, 85, 0.8)',
      padding: '12px 16px',
    },
  },
  
  // Crosshair styling
  crosshair: {
    light: {
      stroke: '#94A3B8',
      strokeDasharray: '4 4',
      strokeWidth: 1,
    },
    dark: {
      stroke: '#475569',
      strokeDasharray: '4 4',
      strokeWidth: 1,
    },
  },
  
  // Glyph (scatter point) styling
  glyph: {
    defaultSize: 6,
    hoverSize: 8,
    strokeWidth: 2,
  },
  
  // Line styling
  line: {
    strokeWidth: 2.5,
    curve: 'monotoneX' as const,
  },
  
  // Area styling
  area: {
    fillOpacity: 0.15,
    strokeWidth: 2,
  },
  
  // Bar styling
  bar: {
    borderRadius: 4,
    padding: 0.3,
  },
};

// ============================================================================
// LAYOUT DEFAULTS
// ============================================================================

export const layoutDefaults = {
  width: 720,
  height: 420,
  margin: {
    top: 32,
    right: 24,
    bottom: 48,
    left: 56,
  },
};

// ============================================================================
// UTILITIES
// ============================================================================

/**
 * Adjust color brightness for dark theme
 */
function adjustColorBrightness(hex: string, factor: number): string {
  const rgb = hexToRgb(hex);
  if (!rgb) return hex;
  
  const adjusted = {
    r: Math.min(255, Math.round(rgb.r * factor)),
    g: Math.min(255, Math.round(rgb.g * factor)),
    b: Math.min(255, Math.round(rgb.b * factor)),
  };
  
  return rgbToHex(adjusted.r, adjusted.g, adjusted.b);
}

function hexToRgb(hex: string): { r: number; g: number; b: number } | null {
  const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
  return result
    ? {
        r: parseInt(result[1], 16),
        g: parseInt(result[2], 16),
        b: parseInt(result[3], 16),
      }
    : null;
}

function rgbToHex(r: number, g: number, b: number): string {
  return '#' + [r, g, b].map(x => x.toString(16).padStart(2, '0')).join('');
}

/**
 * Get color with opacity
 */
export function colorWithOpacity(hex: string, opacity: number): string {
  const rgb = hexToRgb(hex);
  if (!rgb) return hex;
  return `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, ${opacity})`;
}

/**
 * Format numbers beautifully
 */
export function formatNumber(value: number): string {
  if (Math.abs(value) >= 1e9) {
    return (value / 1e9).toFixed(1) + 'B';
  }
  if (Math.abs(value) >= 1e6) {
    return (value / 1e6).toFixed(1) + 'M';
  }
  if (Math.abs(value) >= 1e3) {
    return (value / 1e3).toFixed(1) + 'K';
  }
  if (Number.isInteger(value)) {
    return value.toLocaleString();
  }
  return value.toFixed(2);
}


