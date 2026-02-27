import { chartStyles, formatNumber, colorWithOpacity } from '../theme';

interface TooltipRendererProps {
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  tooltipData: any;
  colorScale?: (key: string) => string;
  hoverData?: string[];
  isDark?: boolean;
}

export default function TooltipRenderer({
  tooltipData,
  colorScale,
  hoverData,
  isDark = false,
}: TooltipRendererProps) {
  const nearestDatum = tooltipData?.nearestDatum;
  if (!nearestDatum) return null;

  const { datum, key } = nearestDatum;
  const styles = isDark ? chartStyles.tooltip.dark : chartStyles.tooltip.light;
  const color = colorScale ? colorScale(key) : (isDark ? '#E2E8F0' : '#1E293B');

  // Determine which keys to show
  const keysToShow = hoverData
    ? Object.keys(datum).filter((k: string) => hoverData.includes(k))
    : Object.keys(datum);

  return (
    <div
      style={{
        ...styles,
        fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        fontSize: '13px',
        minWidth: '140px',
        maxWidth: '240px',
      }}
    >
      {/* Series indicator with color accent */}
      {key && (
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: '8px',
            marginBottom: '10px',
            paddingBottom: '10px',
            borderBottom: `1px solid ${isDark ? 'rgba(71, 85, 105, 0.5)' : 'rgba(226, 232, 240, 0.8)'}`,
          }}
        >
          {/* Color dot */}
          <div
            style={{
              width: '8px',
              height: '8px',
              borderRadius: '50%',
              backgroundColor: color,
              boxShadow: `0 0 6px ${colorWithOpacity(color, 0.4)}`,
            }}
          />
          <span
            style={{
              fontWeight: 600,
              color: isDark ? '#F1F5F9' : '#1E293B',
              fontSize: '13px',
            }}
          >
            {key}
          </span>
        </div>
      )}
      
      {/* Data values */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
        {keysToShow.map((k: string) => (
          <div
            key={k}
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              gap: '16px',
            }}
          >
            <span
              style={{
                color: isDark ? '#94A3B8' : '#64748B',
                fontSize: '12px',
                fontWeight: 500,
              }}
            >
              {formatLabel(k)}
            </span>
            <span
              style={{
                fontWeight: 600,
                color: isDark ? '#E2E8F0' : '#1E293B',
                fontVariantNumeric: 'tabular-nums',
                fontSize: '13px',
              }}
            >
              {formatValue(datum[k])}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}

/**
 * Format label for display (capitalize, handle underscores)
 */
function formatLabel(label: string): string {
  return label
    .replace(/_/g, ' ')
    .replace(/\b\w/g, (c) => c.toUpperCase());
}

/**
 * Format values beautifully with appropriate precision
 */
function formatValue(value: unknown): string {
  if (value === null || value === undefined) return '—';
  
  if (typeof value === 'number') {
    // Large numbers get abbreviated
    if (Math.abs(value) >= 1e6) {
      return formatNumber(value);
    }
    // Integers display without decimals
    if (Number.isInteger(value)) {
      return value.toLocaleString();
    }
    // Decimals get 2 places
    return value.toLocaleString(undefined, { 
      minimumFractionDigits: 2, 
      maximumFractionDigits: 2 
    });
  }
  
  // Dates
  if (value instanceof Date) {
    return value.toLocaleDateString(undefined, {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    });
  }
  
  // ISO date strings
  if (typeof value === 'string' && /^\d{4}-\d{2}-\d{2}/.test(value)) {
    const date = new Date(value);
    if (!isNaN(date.getTime())) {
      return date.toLocaleDateString(undefined, {
        month: 'short',
        day: 'numeric',
        year: 'numeric',
      });
    }
  }
  
  return String(value);
}
