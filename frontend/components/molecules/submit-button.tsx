interface SubmitButtonProps {
  isLoading: boolean;
  disabled: boolean;
  onClick: () => void;
}

export default function SubmitButton({ isLoading, disabled, onClick }: SubmitButtonProps) {
  return (
    <button
      className={`rounded w-min px-2 py-1 text-white text-xl flex items-center justify-center ${
        disabled ? 'bg-[#ffd6d6]' : 'bg-[#fd8a8a]'
      }`}
      onClick={onClick}
      disabled={disabled || isLoading}
    >
      {isLoading ? (
        <svg className="h-7 w-7" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
          <radialGradient id="a7" cx=".66" fx=".66" cy=".3125" fy=".3125" gradientTransform="scale(1.5)">
            <stop offset="0" stopColor="#FFFFFF" />
            <stop offset=".3" stopColor="#FFFFFF" stopOpacity=".9" />
            <stop offset=".6" stopColor="#FFFFFF" stopOpacity=".6" />
            <stop offset=".8" stopColor="#FFFFFF" stopOpacity=".3" />
            <stop offset="1" stopColor="#FFFFFF" stopOpacity="0" />
          </radialGradient>
          <circle
            style={{ transformOrigin: 'center' }}
            fill="none"
            stroke="url(#a7)"
            strokeWidth="15"
            strokeLinecap="round"
            strokeDasharray="200 1000"
            strokeDashoffset="0"
            cx="100"
            cy="100"
            r="70"
          >
            <animateTransform
              type="rotate"
              attributeName="transform"
              calcMode="spline"
              dur="2s"
              values="360;0"
              keyTimes="0;1"
              keySplines="0 0 1 1"
              repeatCount="indefinite"
            />
          </circle>
          <circle
            style={{ transformOrigin: 'center' }}
            fill="none"
            opacity=".2"
            stroke="#FFFFFF"
            strokeWidth="15"
            strokeLinecap="round"
            cx="100"
            cy="100"
            r="70"
          />
        </svg>
      ) : (
        'submit'
      )}
    </button>
  );
}
