```typescript
import {
  Composition,
  Sequence,
  AbsoluteFill,
  Img,
  staticFile,
  useVideoConfig,
  useCurrentFrame,
  interpolate,
} from 'remotion';
import React from 'react';

// --- Constants ---
const FPS = 30; // Frames per second
const SCENE_DURATION_SECONDS = 4; // Duration of each scene in seconds
const SCENE_DURATION_FRAMES = SCENE_DURATION_SECONDS * FPS; // Duration of each scene in frames
const FADE_DURATION_SECONDS = 0.5; // Duration of fade-in/fade-out in seconds
const FADE_DURATION_FRAMES = FADE_DURATION_SECONDS * FPS; // Duration of fade-in/fade-out in frames

// --- Storyboard Data ---
const STORYBOARD_DATA = [
  {'scene_number': 1, 'image': 'AHD_6008.jpg', 'caption': 'A single glance, a world transformed.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 2, 'image': 'AHD_6065.jpg', 'caption': 'Two hearts, perfectly aligned, forever entwined.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 3, 'image': 'AHD_6142.jpg', 'caption': 'In every look, a silent promise made.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 4, 'image': 'AHD_6148.jpg', 'caption': 'A love story whispered in their eyes.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 5, 'image': 'AHD_6076.jpg', 'caption': 'The pure joy of a shared dream realized.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 6, 'image': 'AHD_6020.jpg', 'caption': 'Bound by laughter, sealed with a smile.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 7, 'image': 'AHD_6024.jpg', 'caption': 'Radiant happiness, a moment held close.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 8, 'image': 'AHD_6052.jpg', 'caption': 'The melody of their shared delight.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 9, 'image': 'AHD_6157.jpg', 'caption': 'Wrapped in an embrace, lost in bliss.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 10, 'image': 'AHD_6106.jpg', 'caption': 'Every day, a new reason to smile together.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 11, 'image': 'AHD_6163.jpg', 'caption': 'This is forever, etched in their hearts.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4},
  {'scene_number': 12, 'image': 'AHD_6160.jpg', 'caption': 'Hand in hand, towards an endless horizon.', 'transition_in': 'fade', 'transition_out': 'fade', 'duration': 4}
];

// --- Scene Component ---
interface SceneProps {
  imageSrc: string;
  caption: string;
  durationInFrames: number;
}

const Scene: React.FC<SceneProps> = ({
  imageSrc,
  caption,
  durationInFrames,
}) => {
  const frame = useCurrentFrame(); // Frame relative to the start of this Sequence
  const { width, height } = useVideoConfig();

  // Opacity for the entire scene (image and potential background color)
  const sceneOpacity = interpolate(
    frame,
    [0, FADE_DURATION_FRAMES, durationInFrames - FADE_DURATION_FRAMES, durationInFrames],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  // Opacity for the text, appearing slightly after image fades in and fading out slightly before image
  const textOpacity = interpolate(
    frame,
    [FADE_DURATION_FRAMES / 2, FADE_DURATION_FRAMES, durationInFrames - FADE_DURATION_FRAMES, durationInFrames - FADE_DURATION_FRAMES / 2],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <AbsoluteFill style={{ opacity: sceneOpacity }}>
      <Img
        src={staticFile(imageSrc)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover', // Ensures the image covers the entire screen
        }}
      />
      <AbsoluteFill
        style={{
          // Gradient overlay for better text readability
          background: 'linear-gradient(to top, rgba(0,0,0,0.7) 0%, rgba(0,0,0,0) 100%)',
          justifyContent: 'flex-end',
          padding: '5%',
          opacity: textOpacity,
        }}
      >
        <h1
          style={{
            fontFamily: 'sans-serif',
            fontSize: '3em',
            color: 'white',
            textAlign: 'center',
            marginBottom: '20px',
            textShadow: '2px 2px 4px rgba(0,0,0,0.8)', // Shadow for text contrast
            lineHeight: 1.2,
          }}
        >
          {caption}
        </h1>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// --- Main Video Composition Component ---
interface VideoCompositionProps {
  storyboard: typeof STORYBOARD_DATA;
}

const VideoComposition: React.FC<VideoCompositionProps> = ({ storyboard }) => {
  return (
    <AbsoluteFill>
      {storyboard.map((scene, index) => {
        const fromFrame = index * SCENE_DURATION_FRAMES;
        const durationFrames = scene.duration * FPS;

        return (
          <Sequence
            key={`scene-${scene.scene_number}`}
            from={fromFrame}
            duration={durationFrames}
          >
            <Scene
              imageSrc={scene.image}
              caption={scene.caption}
              durationInFrames={durationFrames}
            />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

// --- Remotion Entry Point ---
export const RemotionVideo: React.FC = () => {
  const totalDurationFrames = STORYBOARD_DATA.length * SCENE_DURATION_FRAMES;

  return (
    <>
      <Composition
        id="MyVideo"
        component={VideoComposition}
        durationInFrames={totalDurationFrames}
        fps={FPS}
        width={1920} // Standard HD width
        height={1080} // Standard HD height
        defaultProps={{
          storyboard: STORYBOARD_DATA,
        }}
      />
      {/* You can add more compositions here if needed */}
    </>
  );
};
```